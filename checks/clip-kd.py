import sys
from pathlib import Path
import torch

d = torch.double


def text(x, y, s, anchor="middle", size=12, colour="#1a1a1a"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{colour}" font-size="{size}">{s}</text>'


def box(x, y, w, h, fill="#fff", stroke="#555", width=1, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{width}"{extra}/>')


def line(x1, y1, x2, y2, stroke="#888", width=1, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def figure(chapter, name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="12" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures") / chapter / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


scores = {"baseline": 30.6, "CRD": 31.9, "FD": 34.2, "FD+ICL+CRD": 34.9}
gains = {k: round(v - scores["baseline"], 1) for k, v in scores.items()}
print(gains)
assert gains == {"baseline": 0, "CRD": 1.3, "FD": 3.6, "FD+ICL+CRD": 4.3}
assert round(scores["FD"] - scores["CRD"], 1) == 2.3

g = torch.Generator().manual_seed(1)
unit = lambda x: x / x.norm(dim=-1, keepdim=True)
a, b = unit(torch.randn(5, 8, generator=g, dtype=d)), unit(torch.randn(5, 8, generator=g, dtype=d))
torch.testing.assert_close((a - b).pow(2).sum(1), 2 - 2 * (a * b).sum(1))

# KL(p || q) = H(p, q) - H(p), so KL and soft cross-entropy share gradients in the student
p = torch.softmax(torch.randn(4, generator=g, dtype=d), 0)
z = torch.randn(4, generator=g, dtype=d, requires_grad=True)
ce = -(p * torch.log_softmax(z, 0)).sum()
kl = (p * (p.log() - torch.log_softmax(z, 0))).sum()
torch.testing.assert_close(kl, ce + (p * p.log()).sum())
torch.testing.assert_close(torch.autograd.grad(ce, z, retain_graph=True)[0], torch.autograd.grad(kl, z)[0])

# A rotated student keeps every image-text score but moves every coordinate
R = torch.linalg.qr(torch.randn(8, 8, generator=g, dtype=d))[0]
v, s = a, b
torch.testing.assert_close((v @ R) @ (s @ R).T, v @ s.T)
fd = ((v - v @ R).pow(2).sum(1) + (s - s @ R).pow(2).sum(1)).mean()
assert fd > 1

# Table 5 (same table, teacher ViT-B/16, ViT-T/16 student)
assert round(40.8 - 30.6, 1) == 10.2 and round(42.6 - 30.6, 1) == 12.0

body = text(8, 18, "ImageNet zero-shot top-1 (%), ViT-T/16 student", "start", 12)
X = lambda v: 110 + (v - 30) * 45
for t in range(30, 36):
    body += line(X(t), 30, X(t), 150, "#ddd") + text(X(t), 166, str(t), size=11)
for i, (name, v) in enumerate(scores.items()):
    y = 48 + 28 * i
    body += text(100, y + 4, name, "end")
    body += f'<circle cx="{X(v):.1f}" cy="{y}" r="6" fill="#2563b0"/>' + text(f"{X(v):.1f}", y - 10, f"{v}", size=11)
body += text(8, 200, "A crossed design (cells to be filled)", "start", 12)
for j, h in enumerate(("affinity", "feature MSE")):
    body += text(170 + 100 * j, 220, h)
for i, h in enumerate(("random init", "inherited init")):
    body += text(114, 246 + 36 * i, h, "end")
    for j in range(2):
        body += box(120 + 100 * j, 228 + 36 * i, 100, 32) + text(170 + 100 * j, 249 + 36 * i, "?", size=14, colour="#777")
figure("clip-kd", "scores-and-design.svg", 306, body)
print("clip-kd ok")
