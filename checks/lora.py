import sys
from pathlib import Path
import torch

torch.manual_seed(0)
D = torch.float64
m, n, r, c = 12, 9, 2, 8 / 2
W = torch.randn(m, n, dtype=D)
A = torch.randn(r, n, dtype=D).requires_grad_()
B = torch.zeros(m, r, dtype=D).requires_grad_()
x = torch.randn(5, n, dtype=D)
t = torch.randn(5, m, dtype=D)


def loss_fn(W_eff):
    return 0.5 * ((x @ W_eff.T - t) ** 2).sum()


def grads():
    W_eff = (W + c * B @ A).detach().requires_grad_()
    loss_fn(W_eff).backward()
    A.grad = B.grad = None
    loss_fn(W + c * B @ A).backward()
    return W_eff.grad


G = grads()
torch.testing.assert_close(B.grad, c * G @ A.T)
torch.testing.assert_close(A.grad, c * B.T @ G, atol=1e-12, rtol=0)
assert A.grad.abs().max() == 0 and B.grad.abs().max() > 0

# The same gradient from per-token vectors, without forming the m by n matrix.
u = x @ A.T
delta = u @ (c * B.T) + x @ W.T - t
torch.testing.assert_close(c * delta.T @ u, B.grad)

with torch.no_grad():
    B -= 1e-2 * B.grad
grads()
assert A.grad.abs().max() > 0
change = (c * B @ A).detach()
assert torch.linalg.matrix_rank(change) <= r

# Merge.
merged = (W + c * B @ A).detach()
split = x @ W.T + c * (x @ A.T) @ B.T
torch.testing.assert_close(x @ merged.T, split.detach())

# Counts.
m, n, r = 512, 512, 8
dense, low = m * n, r * (m + n)
assert (dense, low, dense // low) == (262144, 8192, 32)
assert (4 * dense, dense + 4 * low) == (1048576, 294912)
assert round(4 * dense / (dense + 4 * low), 2) == 3.56
assert m * n * r == 2097152


def figure():
    def box(x_, y, w, h, fill, label, sub):
        return (f'<rect x="{x_}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#1a1a1a"/>'
                f'<text x="{x_ + w / 2}" y="{y + h / 2 - 2}" text-anchor="middle">{label}</text>'
                f'<text x="{x_ + w / 2}" y="{y + h / 2 + 16}" text-anchor="middle" font-size="12">{sub}</text>')

    body = '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8z"/></marker></defs>'
    line = '<path d="{}" fill="none" stroke="#1a1a1a" marker-end="url(#a)"/>'
    body += '<text x="14" y="105">x</text>'
    body += box(90, 30, 180, 54, "#d9d9d9", "frozen W", "512 x 512 = 262144")
    body += box(60, 150, 90, 54, "#cfe0f3", "A", "8 x 512")
    body += box(210, 150, 90, 54, "#cfe0f3", "B", "512 x 8")
    body += line.format("M26 100H40V57H88") + line.format("M26 100H40V177H58")
    body += line.format("M150 177H208") + '<text x="180" y="170" text-anchor="middle" font-size="12">8</text>'
    body += line.format("M270 57H330V92") + line.format("M300 177H330V110")
    body += '<circle cx="330" cy="101" r="9" fill="#fff" stroke="#1a1a1a"/><text x="330" y="106" text-anchor="middle">+</text>'
    body += line.format("M339 101H356")
    body += '<text x="180" y="226" text-anchor="middle">trained: 8 x (512 + 512) = 8192, scaled by c</text>'
    body += '<text x="180" y="18" text-anchor="middle">Frozen path (grey), trained path (blue)</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 238" font-family="sans-serif" font-size="13" '
            f'fill="#1a1a1a"><rect width="360" height="238" fill="#fff"/>{body}</svg>\n')


path = Path("public/figures/lora/parallel-path.svg")
svg = figure()
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("lora ok")
