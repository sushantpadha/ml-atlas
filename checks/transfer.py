import sys
from pathlib import Path
import torch

d = torch.double
A = torch.tensor([[[2., 0.], [0., 0.]], [[0., 1.], [1., 0.]]], dtype=d)  # [C, H, W]


def pooled(A):
    Q = A.pow(2).sum(0).flatten()  # [H*W]
    norm = Q.norm()
    if norm == 0:
        raise ValueError("zero attention map")
    return Q / norm


Q = A.pow(2).sum(0)
torch.testing.assert_close(Q, torch.tensor([[4., 1.], [1., 0.]], dtype=d))
print(pooled(A).tolist(), Q.norm().item())
torch.testing.assert_close(pooled(A), torch.tensor([4., 1., 1., 0.], dtype=d) / 18 ** 0.5)
torch.testing.assert_close(pooled(A[[1, 0]]), pooled(A))
torch.testing.assert_close(pooled(-3 * A), pooled(A))
# Any orthogonal mixing of channels, chosen separately at each site, leaves the map unchanged
torch.manual_seed(0)
R = torch.linalg.qr(torch.randn(4, 2, 2, dtype=d))[0]  # one [C, C] matrix per site
mixed = torch.einsum("sij,js->is", R, A.flatten(1)).reshape_as(A)
assert not torch.allclose(mixed, A)
torch.testing.assert_close(pooled(mixed), pooled(A))
# Scaling one channel does change it
assert not torch.allclose(pooled(A * torch.tensor([1., 3.], dtype=d)[:, None, None]), pooled(A))
# Different channel counts compare on the same grid
B = Q.sqrt()[None]  # one channel
torch.testing.assert_close((pooled(A) - pooled(B)).norm().item(), 0.0, atol=1e-12, rtol=0)
# At the zero tensor the gradient of the raw map vanishes
Z = torch.zeros_like(A, requires_grad=True)
Z.pow(2).sum(0).sum().backward()
assert Z.grad.abs().sum() == 0

def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/transfer") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def text(x, y, s, anchor="middle", colour="#1a1a1a", size=13):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{colour}" font-size="{size}">{s}</text>'


def grid(x, y, values, label):
    out = text(x + 36, y - 8, label)
    for r in range(2):
        for c in range(2):
            v = values[r][c]
            shade = int(255 - 150 * v / max(max(row) for row in values))
            out += f'<rect x="{x + 36 * c}" y="{y + 36 * r}" width="36" height="36" fill="rgb({shade},{shade},255)" stroke="#555"/>'
            out += text(x + 36 * c + 18, y + 36 * r + 23, f"{v:g}")
    return out


body = ""
for row, (order, title) in enumerate((((0, 1), "original order"), ((1, 0), "channels swapped"))):
    y = 45 + 130 * row
    B = A[list(order)]
    body += text(8, y - 30, title, "start", size=14)
    body += grid(10, y, B[0].tolist(), "channel 1") + grid(100, y, B[1].tolist(), "channel 2")
    body += text(218, y + 41, "&#8594;", size=22)
    body += grid(250, y, B.pow(2).sum(0).tolist(), "sum of squares")
figure("channel-swap.svg", 258, body)
print("transfer ok")

# One token with 100 times the energy of each of 49 others.
norm = (100**2 + 49) ** .5
assert round(100 / norm, 3) == .998 and round(1 / norm, 3) == .010
