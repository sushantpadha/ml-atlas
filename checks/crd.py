import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/crd") / name
    if "--figures" in sys.argv:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def text(x, y, s, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>'


def arrow(x1, y1, x2, y2, color="#1a1a1a", dash=""):
    a = math.atan2(y2 - y1, x2 - x1)
    head = " ".join(f"{x2 - 8 * math.cos(a + d):.1f},{y2 - 8 * math.sin(a + d):.1f}" for d in (0.4, -0.4))
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="1.5" fill="none"{extra}/>'
            f'<polygon points="{x2},{y2} {head}" fill="{color}"/>')


def box(x, y, w, h, label, fill="#f2f2f2"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#666"/>'
            + text(x + w / 2, y + h / 2 + 5, label))


def posterior(r, K):
    return r / (r + K)


assert posterior(1, 1) == 0.5 and round(posterior(1, 16), 4) == round(1 / 17, 4)
assert round(posterior(16, 1), 3) == 0.941 and posterior(16, 16) == 0.5
# The pointwise maximiser of P log h + K Q log(1 - h).
P, Q, K = 0.3, 0.02, 16
grid = torch.linspace(1e-6, 1 - 1e-6, 200001, dtype=torch.double)
value = P * grid.log() + K * Q * (-grid).log1p()
assert abs(grid[value.argmax()].item() - P / (P + K * Q)) < 1e-4

M, K, tau = 50000, 16384, 0.1
c = K / M


def critic(s):
    return math.exp(s / tau) / (math.exp(s / tau) + c)


assert round(c, 3) == 0.328
assert round(critic(0.8), 5) == 0.99989 and round(critic(0.0), 3) == 0.753 and round(critic(-0.5), 3) == 0.020
for s in (-0.5, 0.0, 0.8):
    r = M * math.exp(s / tau)
    assert math.isclose(critic(s), r / (r + K))
assert round(tau * math.log(c), 3) == -0.112 and critic(tau * math.log(c)) == 0.5

# The bound L(h) <= L(h*) <= I - log K and its shortfall, on a random joint table of T and S.
torch.manual_seed(0)
joint = torch.rand(6, 5, dtype=torch.double) ** 4
joint /= joint.sum()
product = joint.sum(1, keepdim=True) * joint.sum(0, keepdim=True)
ratio = joint / product
information = (joint * ratio.log()).sum()


def objective(h, k, p=joint, q=product):
    return (p * h.log()).sum() + k * (q * (1 - h).log()).sum()


assert math.isclose((product * ratio).sum(), 1)
previous = math.inf
for k in (1, 4, 16, 256, 10**6):
    best = objective(ratio / (ratio + k), k)
    gap = information - math.log(k) - best
    assert math.isclose(gap, (product * (ratio + k) * (1 + ratio / k).log()).sum(), rel_tol=1e-6)
    assert 1 <= gap < previous
    previous = gap
    for _ in range(20):
        assert objective(torch.rand_like(joint).clamp(1e-3, 1 - 1e-3), k) <= best
assert previous < 1.0001
# A constant student feature makes T and S independent, and the best critic reports the prior.
flat = torch.ones(6, 1, dtype=torch.double) / 6
assert math.isclose(objective(flat * 0 + 1 / 17, 16, flat, flat), 16 * math.log(16) - 17 * math.log(17))


def certified(k):  # idealised dataset: r = M on matched pairs, 0 elsewhere
    return math.log(M) - (1 + k / M) * math.log(1 + M / k)


assert round(math.log(M), 2) == 10.82 and abs(certified(1)) < 1e-3 and round(certified(16384), 2) == 8.96
# The released code divides by M times the mean score, so the implied ratios average 1.
e = torch.exp(torch.rand(100, dtype=torch.double) / tau)
implied = M * e / (M * e.mean())
assert math.isclose(implied.mean(), 1)
assert 64 * (K + 1) == 1048640 and M * 128 == 6_400_000

sample = """import math
import torch
import torch.nn.functional as F

M, B, K, d, tau = 1000, 4, 16, 8, 0.1
bank_s = F.normalize(torch.randn(M, d), dim=1)      # student rows from earlier steps
index = torch.randperm(M)[:B]                       # examples in this batch
t = F.normalize(torch.randn(B, d), dim=1)           # g_T(teacher feature), anchors
s = F.normalize(torch.randn(B, d, requires_grad=True), dim=1)   # g_S(student feature)

# K draws per anchor from the other M - 1 rows
neg = torch.randint(M - 1, (B, K))
neg += (neg >= index[:, None]).long()
scores = torch.cat([(t * s).sum(1, keepdim=True), torch.einsum("bd,bkd->bk", t, bank_s[neg])], 1)
logit = scores / tau - math.log(K / M)              # sigmoid(logit) is h
label = torch.zeros_like(logit)
label[:, 0] = 1
loss = F.binary_cross_entropy_with_logits(logit, label, reduction="sum") / B
loss.backward()
bank_s[index] = s.detach()                          # refresh after use
print(loss)"""
exec(sample)
h = torch.sigmoid(logit)
torch.testing.assert_close(h, torch.exp(scores / tau) / (torch.exp(scores / tau) + K / M))
assert not (neg == index[:, None]).any()

X0, X1, Y0, Y1 = 50, 345, 215, 25
lo, hi = -6, 8  # log2 of P/Q


def px(e):
    return X0 + (X1 - X0) * (e - lo) / (hi - lo)


def py(h):
    return Y0 - (Y0 - Y1) * h


body = f'<path d="M{X0} {Y1}V{Y0}H{X1}" stroke="#1a1a1a" fill="none"/>'
for v in (0, 0.5, 1):
    body += text(X0 - 6, py(v) + 4, v, "end") + f'<path d="M{X0} {py(v)}H{X1}" stroke="#ddd"/>'
for e, label in [(-6, "1/64"), (-2, "1/4"), (0, "1"), (4, "16"), (8, "256")]:
    body += f'<path d="M{px(e):.1f} {Y0}v4" stroke="#1a1a1a"/>' + text(f"{px(e):.1f}", Y0 + 18, label)
body += text(197, 252, "density ratio P/Q (log scale)") + text(8, 15, "optimal h", "start")
for K_, color, lx, ly in [(1, "#2563b0", 148, 70), (16, "#c2571a", 292, 135)]:
    pts = " ".join(f"{px(e / 10):.1f},{py(posterior(2 ** (e / 10), K_)):.1f}" for e in range(lo * 10, hi * 10 + 1))
    body += f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"/>'
    body += text(lx, ly, f"K = {K_}", extra=f'fill="{color}"')
figure("posterior.svg", 262, body)

print("crd ok")
