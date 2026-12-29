import math
import sys
from pathlib import Path
import torch

m, dp = 0.2, 0.4
a = torch.tensor([1., 0.], dtype=torch.double, requires_grad=True)
p = torch.tensor([0.8, 0.6], dtype=torch.double, requires_grad=True)


def run(dn):
    c = 1 - dn / 2
    n = torch.tensor([c, math.sqrt(1 - c * c)], dtype=torch.double, requires_grad=True)
    loss = torch.relu(((a - p) ** 2).sum() - ((a - n) ** 2).sum() + m)
    return n, loss, torch.autograd.grad(loss, (a, p, n))


n, loss, (ga, gp, gn) = run(0.5)
torch.testing.assert_close(loss.item(), 0.1)
torch.testing.assert_close(loss, torch.relu(2 * a @ (n - p) + m))
torch.testing.assert_close(n.detach(), torch.tensor([0.75, 0.661438], dtype=torch.double), atol=1e-6, rtol=0)
# Gradients of the squared-distance form, before any sphere constraint.
torch.testing.assert_close(ga, 2 * (n - p).detach())
torch.testing.assert_close(gp, -2 * (a - p).detach())
torch.testing.assert_close(gn, 2 * (a - n).detach())
# Moving a along the sphere sees only the tangential part, where the two forms agree.
tangent = torch.eye(2, dtype=torch.double) - torch.outer(a, a).detach()
torch.testing.assert_close(tangent @ ga, tangent @ (2 * (n - p)).detach())

n, loss, grads = run(0.9)
assert loss.item() == 0 and all((g == 0).all() for g in grads)

gaps = [math.sqrt(d + m) - math.sqrt(d) for d in (0.4, 2.0)]
assert [round(g, 3) for g in gaps] == [0.142, 0.069]


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/triplet") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


X = lambda v: 45 + 300 * v
Y = lambda v: 190 - 250 * v
curve = " ".join(f"{X(v):.1f},{Y(max(0, dp - v + m)):.1f}" for v in (0, dp + m, 1.0))
body = f'<rect x="{X(dp):.1f}" y="{Y(0.6):.1f}" width="{X(dp + m) - X(dp):.1f}" height="{Y(0) - Y(0.6):.1f}" fill="#eee"/>'
body += f'<path d="M45 {Y(0)}H350M45 {Y(0)}V30" stroke="#888" fill="none"/>'
body += f'<polyline points="{curve}" fill="none" stroke="#2563b0" stroke-width="2.5"/>'
for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
    body += f'<text x="{X(v):.1f}" y="208" text-anchor="middle">{v:g}</text>'
for v in (0.2, 0.4, 0.6):
    body += f'<text x="38" y="{Y(v) + 4:.1f}" text-anchor="end">{v:g}</text>'
for v in (dp, dp + m):
    body += f'<circle cx="{X(v):.1f}" cy="{Y(max(0, dp + m - v)):.1f}" r="4"/>'
body += f'<text x="{X(0.5):.1f}" y="30" text-anchor="middle">semi-hard</text>'
body += f'<text x="{X(0.2):.1f}" y="30" text-anchor="middle">hard</text>'
body += f'<text x="{X(0.8):.1f}" y="30" text-anchor="middle">zero loss</text>'
body += '<text x="12" y="18">Loss</text><text x="195" y="230" text-anchor="middle">Negative distance Dn (squared)</text>'
figure("hinge.svg", 240, body)
print("triplet ok")

assert run(0.3)[1].item() > m > run(0.5)[1].item() > 0
same = a.detach().repeat(3, 1).requires_grad_()
anchor, pos, neg = same
collapsed = torch.relu((anchor-pos).square().sum() - (anchor-neg).square().sum() + m)
assert collapsed.item() == m and not torch.autograd.grad(collapsed, same)[0].any()
