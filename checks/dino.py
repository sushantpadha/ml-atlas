import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/dino") / name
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


def soft(v, T):
    return (v / T).softmax(-1)


v = torch.tensor([[5., 1., 0.], [5., 0., 1.]], dtype=torch.double)
p = soft(v, 0.1)
assert (p[:, 0] > 0.999).all()
c = torch.tensor([5., .5, .5], dtype=torch.double)
sharp = soft(v - c, 0.1)
assert sharp[0].argmax() == 1 and sharp[1].argmax() == 2
assert [round(x, 3) for x in sharp[0].tolist()] == [0.007, 0.993, 0.000], sharp[0]
flat = soft(v - c, 1.0)
assert [round(x, 3) for x in flat[0].tolist()] == [0.307, 0.506, 0.186], flat[0]
# Centre converges geometrically to a constant teacher output.
cn, m = torch.zeros(3, dtype=torch.double), 0.9
for n in range(50):
    cn = m * cn + (1 - m) * v[0]
torch.testing.assert_close(v[0] - cn, m ** 50 * v[0])
K = 3
u = torch.full((K,), 1 / K)
e = torch.tensor([1., 0, 0])
assert math.isclose(-(u * u.log()).sum().item(), math.log(3), rel_tol=1e-6)
assert -(e * e.clamp_min(1e-12).log()).sum().item() == 0
assert round(math.log(65536), 2) == 11.09
assert 2 * (2 + 1) == 6 and 2 * (6 + 1) == 14

# Matching distributions needs student gaps T_s / T_t times the centred teacher gaps.
gaps = v[0] - c
torch.testing.assert_close(soft(gaps * .1 / .04, .1), soft(gaps, .04))
small = torch.tensor([.1, 0., -.1], dtype=torch.double)
assert soft(small, .04).max() > soft(small, .1).max() and round(.1 / .04, 1) == 2.5
# A centre that follows a constant output at m = 0.999 still retains most of the gap after 100 steps.
assert .999 ** 100 > .9 and .9 ** 100 < 1e-4

sample = """import torch

def loss_fn(student_logits, teacher_logits, center, t_s=0.1, t_t=0.04):
    # student: 2 + L views of [B, K], global views first; teacher: the 2 global views
    total, terms = 0.0, 0
    for g, v in enumerate(teacher_logits):
        p = ((v.detach() - center) / t_t).softmax(1)
        for i, u in enumerate(student_logits):
            if i != g:
                total = total - (p * (u / t_s).log_softmax(1)).sum(1).mean()
                terms += 1
    return total / terms, terms

B, K, L = 4, 8, 2
student = [torch.randn(B, K, requires_grad=True) for _ in range(2 + L)]
teacher = [torch.randn(B, K) for _ in range(2)]
center = torch.zeros(K)
loss, terms = loss_fn(student, teacher, center)
loss.backward()
m = 0.9
center = m * center + (1 - m) * torch.cat(teacher).mean(0)      # after the loss
# then, for each parameter pair: theta_t = lam * theta_t + (1 - lam) * theta_s
print(loss, terms)"""
exec(sample)
assert terms == 6

body = ""
ys = {"g1": 40, "g2": 92, "l1": 144, "l2": 196}
names = {"g1": "global 1", "g2": "global 2", "l1": "local 1", "l2": "local 2"}
body += text(66, 18, "teacher") + text(294, 18, "student")
for key in ("g1", "g2"):
    body += box(20, ys[key], 92, 30, names[key], "#f2f2f2")
for key, y in ys.items():
    body += box(248, y, 92, 30, names[key], "#e3ecf7")
for g, color in (("g1", "#2563b0"), ("g2", "#c2571a")):
    for key, y in ys.items():
        if key != g:
            body += arrow(112, ys[g] + 15, 248, y + 15, color)
body += text(14, 160, "no gradient", "start") + text(14, 178, "into teacher", "start")
body += text(180, 250, "arrow: teacher target for a student view")
figure("edges.svg", 262, body)

print("dino ok")
