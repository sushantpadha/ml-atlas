import math
import sys
from pathlib import Path
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/zero-shot") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def unit(deg):
    r = math.radians(deg)
    return torch.tensor([math.cos(r), math.sin(r)])


def weight(angles):
    return F.normalize(torch.stack([unit(a) for a in angles]).mean(0), dim=0)


# Template embeddings, as angles in the plane.
dog = [20, 60]
athlete = [90, 130]
W = torch.stack([weight(dog), weight(athlete)])
u = unit(68)
tau = 0.1
z = W @ u / tau
p = z.softmax(0)
print("W", W, "z", z, "p", p)
assert abs(z[0].item() - 8.83) < 5e-3 and abs(z[1].item() - 7.43) < 5e-3 and abs(p[0].item() - 0.802) < 5e-4
# Change one athlete template from 90 to 70 degrees.
W2 = torch.stack([W[0], weight([70, 130])])
z2 = W2 @ u / tau
p2 = z2.softmax(0)
print("changed", z2, p2)
assert abs(z2[1].item() - 8.48) < 5e-3 and abs(p2[0].item() - 0.586) < 5e-4
# Averaging raw unit vectors then normalising gives the bisector for equal weights.
torch.testing.assert_close(W[0], unit(40))
torch.testing.assert_close(W[1], unit(110))
# Add a third class.
z3 = torch.cat([z, torch.tensor([float(unit(75) @ u / tau)])])
p3 = z3.softmax(0)
print("three", z3, p3)
assert abs(z3[2].item() - 9.93) < 5e-3
assert abs(p3[0].item() - 0.236) < 5e-4 and abs(p3[1].item() - 0.058) < 5e-4 and abs(p3[2].item() - 0.706) < 5e-4
torch.testing.assert_close(p3[0] / p3[1], p[0] / p[1])
Z = torch.logsumexp(z, 0)
torch.testing.assert_close(p3[:2], p * torch.sigmoid(Z - z3[2]))

# Linear head on the normalised feature, and the ranking on the raw feature.
torch.manual_seed(0)
feats = torch.randn(5, 7)
Wc = F.normalize(torch.randn(3, 7), dim=1)
head = torch.nn.Linear(7, 3, bias=False)
with torch.no_grad():
    head.weight.copy_(Wc / tau)
U = F.normalize(feats, dim=1)
torch.testing.assert_close(head(U), U @ Wc.T / tau)
assert torch.equal((feats @ Wc.T).argmax(1), head(U).argmax(1))

exec('''
import torch
import torch.nn.functional as F

C, M, d, B = 2, 3, 4, 5
templates = F.normalize(torch.randn(C, M, d), dim=-1)    # one row per class and template
W = F.normalize(templates.mean(dim=1), dim=-1)           # [C, d], cache this
U = F.normalize(torch.randn(B, d), dim=-1)               # [B, d], image embeddings
logits = U @ W.T / 0.01                                  # [B, C]
prediction = logits.argmax(dim=1)                        # [B]
print(prediction)
''', {})


def arrow(x0, y0, v, length, colour, dash="none", width=2.5):
    x1, y1 = x0 + length * v[0].item(), y0 - length * v[1].item()
    a = math.atan2(y1 - y0, x1 - x0)
    head = " ".join(f"{x1 - 9 * math.cos(a + s):.1f},{y1 - 9 * math.sin(a + s):.1f}" for s in (0.4, -0.4))
    return (f'<path d="M{x0} {y0}L{x1:.1f} {y1:.1f}" stroke="{colour}" stroke-width="{width}" '
            f'stroke-dasharray="{dash}" fill="none"/><polygon points="{x1:.1f},{y1:.1f} {head}" fill="{colour}"/>')


body = ""
for k, (name, angles, colour) in enumerate((("Class 1, dog", dog, "#2563b0"), ("Class 2, athlete", athlete, "#c2620a"))):
    x0, y0 = 120, 150 + 190 * k
    body += f'<text x="10" y="{22 + 190 * k}">{name}</text>'
    body += f'<path d="M{x0 - 110} {y0}A110 110 0 0 1 {x0 + 110} {y0}" fill="none" stroke="#ddd"/>'
    for a in angles:
        body += arrow(x0, y0, unit(a), 110, "#888", width=1.5)
    pair = torch.stack([unit(a) for a in angles])
    ends = [(x0 + 110 * p_[0].item(), y0 - 110 * p_[1].item()) for p_ in pair]
    body += f'<path d="M{ends[0][0]:.1f} {ends[0][1]:.1f}L{ends[1][0]:.1f} {ends[1][1]:.1f}" stroke="#bbb" stroke-dasharray="3 3"/>'
    mean = pair.mean(0)
    mx, my = x0 + 110 * mean[0].item(), y0 - 110 * mean[1].item()
    body += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4" fill="{colour}"/>'
    body += arrow(x0, y0, F.normalize(mean, dim=0), 110, colour)
    body += f'<text x="240" y="{70 + 190 * k}" fill="#666">two templates</text>'
    body += f'<text x="240" y="{90 + 190 * k}" fill="{colour}">dot: their mean</text>'
    body += f'<text x="240" y="{110 + 190 * k}" fill="{colour}">arrow: unit w</text>'
figure("prompt-mean.svg", 362, body)
torch.set_default_dtype(torch.float32)  # later scripts share this process
print("zero-shot ok")

prompts = torch.tensor([[1., 0.], [0., 1.]])
image = torch.tensor([0.8, 0.6])
torch.testing.assert_close(prompts.mean(0) @ image, (prompts @ image).mean())
torch.testing.assert_close(prompts.mean(0).square().sum(), (prompts @ prompts.T).mean())
