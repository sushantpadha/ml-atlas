import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/decoupled") / name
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


def kl(p, q):
    return (p * (p / q).log()).sum().item()


p = torch.tensor([0.8, 0.15, 0.05], dtype=torch.double)
q = torch.tensor([0.6, 0.1, 0.3], dtype=torch.double)


def parts(p, q):
    bp = torch.stack([p[0], 1 - p[0]])
    bq = torch.stack([q[0], 1 - q[0]])
    return kl(bp, bq), kl(p[1:] / (1 - p[0]), q[1:] / (1 - q[0]))


tckd, nckd = parts(p, q)
print(tckd, nckd, kl(p, q))
assert math.isclose(kl(p, q), tckd + 0.2 * nckd)
assert round(tckd, 4) == 0.0915 and round(nckd, 4) == 0.5493 and round(kl(p, q), 4) == 0.2014
assert round(tckd + nckd, 3) == 0.641

sample = """import torch
import torch.nn.functional as F

def decoupled(student, teacher, label, alpha, beta):       # logits [B, C]
    target = F.one_hot(label, student.shape[1]).bool()

    def split(logits):
        log_p = logits.log_softmax(1)
        rest = logits.masked_fill(target, float("-inf"))
        log_target = log_p[target]
        log_rest = rest.logsumexp(1) - logits.logsumexp(1)
        binary = torch.stack([log_target, log_rest], 1)    # [B, 2]
        others = logits[~target].view(len(logits), -1)     # [B, C - 1]
        return binary, others.log_softmax(1)

    (bs, ns), (bt, nt) = split(student), split(teacher.detach())
    tckd = (bt.exp() * (bt - bs)).sum(1)
    nckd = (nt.exp() * (nt - ns)).sum(1)
    return (alpha * tckd + beta * nckd).mean()

student, teacher = torch.randn(4, 5), torch.randn(4, 5)
label = torch.tensor([0, 3, 1, 1])
p = teacher.softmax(1)
beta = 1 - p[torch.arange(4), label]                       # the ordinary weight
full = F.kl_div(student.log_softmax(1), p, reduction="batchmean")
print(decoupled(student, teacher, label, 1.0, beta), full)"""
exec(sample)
torch.testing.assert_close(decoupled(student, teacher, label, 1.0, beta), full)
assert round(1 - 0.5, 2) == 0.5 and math.isclose((1 - 0.5) / (1 - 0.99), 50)

X0, X1, Y0, Y1 = 50, 335, 210, 40


def px(v):
    return X0 + (X1 - X0) * (v - 0.5) / 0.49


def py(w):
    return Y0 - (Y0 - Y1) * w


body = f'<path d="M{X0} {Y1 - 10}V{Y0}H{X1}" stroke="#1a1a1a" fill="none"/>'
for w in (0, 0.5, 1):
    body += text(X0 - 6, py(w) + 4, w, "end")
for v in (0.5, 0.6, 0.7, 0.8, 0.9, 0.99):
    body += f'<path d="M{px(v):.1f} {Y0}v4" stroke="#1a1a1a"/>' + text(f"{px(v):.1f}", Y0 + 18, v)
body += f'<path d="M{X0} {py(1)}H{X1}" stroke="#2563b0" stroke-width="2.5"/>'
body += f'<path d="M{px(0.5):.1f} {py(0.5)}L{px(0.99):.1f} {py(0.01):.1f}" stroke="#c2571a" stroke-width="2.5"/>'
body += text(192, py(1) - 8, "weight on label-versus-rest term: 1", extra='fill="#2563b0"')
body += text(215, 112, "weight on wrong-class term: 1 - p", "middle", 'fill="#c2571a"')
body += text(192, 248, "teacher probability of the label, p") + text(8, 15, "coefficient in ordinary KL", "start")
figure("weights.svg", 258, body)

print("decoupled ok")
