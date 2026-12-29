import sys
from pathlib import Path
import torch

d = torch.double
H = torch.tensor([[2., 0.], [0., 1.], [-1., -1.]], dtype=d)  # [B, d]
R = torch.tensor([[0., 1.], [-1., 0.]], dtype=d)  # quarter turn, row convention
HR = H @ R
torch.testing.assert_close(R @ R.T, torch.eye(2, dtype=d))
torch.testing.assert_close(HR, torch.tensor([[0., 2.], [-1., 0.], [1., -1.]], dtype=d))
gram = H @ H.T
torch.testing.assert_close(HR @ HR.T, gram)
torch.testing.assert_close(gram, torch.tensor([[4., 0., -2.], [0., 1., -1.], [-2., -1., 2.]], dtype=d))
assert (HR - H).pow(2).sum().item() == 14

W = torch.eye(2, dtype=d)  # head [d, C]
torch.testing.assert_close(HR @ (R.T @ W), H @ W)
p = torch.log_softmax(H @ W, 1)
q = torch.log_softmax(HR @ W, 1)
kl = (p.exp() * (p - q)).sum(1).mean().item()
print("KL without compensation", kl)
assert abs(kl - 0.652) < 5e-4

# A fitted linear adapter absorbs the rotation; uniform scaling and shifts change the Gram matrix
A = torch.linalg.lstsq(HR, H).solution
torch.testing.assert_close(HR @ A, H)
torch.testing.assert_close(A, R.T)
torch.testing.assert_close((2 * H) @ (2 * H).T, 4 * gram)
assert not torch.allclose((H + 1) @ (H + 1).T, gram)
relative = lambda X: torch.pdist(X) / torch.pdist(X).mean()
torch.testing.assert_close(relative(2 * HR + 1), relative(H))

def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/families") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def text(x, y, s, anchor="middle", colour="#1a1a1a", size=13):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{colour}" font-size="{size}">{s}</text>'


body = ""
for col, (title, pts) in enumerate((("before, H", H), ("after, HR", HR))):
    cx, cy, s = 90 + col * 180, 100, 30
    X = lambda p: (cx + s * p[0], cy - s * p[1])
    body += text(cx, 18, title)
    body += f'<path d="M{cx - 75} {cy}H{cx + 75}M{cx} {cy - 70}V{cy + 70}" stroke="#ddd"/>'
    xy = [X(r) for r in pts.tolist()]
    body += '<polygon points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in xy) + '" fill="none" stroke="#555" stroke-width="1.5"/>'
    for i, ((x, y), r) in enumerate(zip(xy, pts.tolist())):
        colour = "#c2620a" if i == 0 else "#1a1a1a"
        body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{6 if i == 0 else 4}" fill="{colour}"/>'
        right = x >= cx
        body += text(f"{x + (8 if right else -8):.0f}", f"{y - 7:.0f}", f"{i + 1}", "start" if right else "end", colour)
    a, b = pts[0].tolist()
    body += text(cx, 192, f"row 1 = ({a:g}, {b:g})", colour="#c2620a")
figure("rotated-triangle.svg", 204, body)
print("families ok")
