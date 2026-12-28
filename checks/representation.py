import sys
from pathlib import Path
import torch

# Four items, coded as (colour, shape) with each coordinate -1 or +1.
x = torch.tensor([[-1., -1.], [-1., 1.], [1., -1.], [1., 1.]], dtype=torch.double)


def distances(z, group):
    """Mean squared distance between two views of one group, and between independent draws."""
    within = torch.stack([((z[group == g][:, None] - z[group == g][None]) ** 2).sum(-1).mean()
                          for g in (-1, 1)]).mean().item()
    independent = ((z[:, None] - z[None]) ** 2).sum(-1).mean().item()
    return within, independent


keep_colour = x * torch.tensor([1., 0.])
keep_shape = x * torch.tensor([0., 1.])
constant = torch.zeros_like(x)
for name, group in (("colour", x[:, 0]), ("shape", x[:, 1])):
    for label, z in (("colour", keep_colour), ("shape", keep_shape), ("constant", constant)):
        w, t = distances(z, group)
        want = (0, 0) if label == "constant" else ((0, 2) if label == name else (2, 2))
        assert (w, t) == want, (name, label, w, t)

# The decomposition: independent - within = 2 * trace of the covariance of group means.
torch.manual_seed(0)
z = torch.randn(3, 5, 4, dtype=torch.double)  # groups, equally likely views, features
within = ((z[:, :, None] - z[:, None]) ** 2).sum(-1).mean()
flat = z.reshape(15, 4)
independent = ((flat[:, None] - flat[None]) ** 2).sum(-1).mean()
means = z.mean(1)
between = ((means - means.mean(0)) ** 2).sum(1).mean()
torch.testing.assert_close(independent - within, 2 * between)

# No linear rule Wh+b gets all four labels colour*shape right.
y = x[:, 0] * x[:, 1]
grid = torch.linspace(-2, 2, 21, dtype=torch.double)
rules = torch.cartesian_prod(grid, grid, grid)
scores = rules[:, :2] @ x.T + rules[:, 2:]
assert ((scores > 0) == (y > 0)).sum(1).max().item() == 3


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/representation") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


def mark(cx, cy, item):
    colour = "#2563b0" if item[0] < 0 else "#c2620a"
    if item[1] < 0:
        return f'<circle cx="{cx}" cy="{cy}" r="8" fill="{colour}"/>'
    return f'<rect x="{cx - 8}" y="{cy - 8}" width="16" height="16" fill="{colour}"/>'


body = ""
for left, title, axis in ((0, "Pair by colour", 0), (180, "Pair by shape", 1)):
    body += f'<text x="{left + 90}" y="20" text-anchor="middle">{title}</text>'
    for item in x.tolist():
        cx = left + (50 if item[axis] < 0 else 130)
        cy = 62 if item[1 - axis] < 0 else 98
        body += mark(cx, cy, item)
    for gx in (left + 50, left + 130):
        body += f'<rect x="{gx - 18}" y="42" width="36" height="76" rx="18" fill="none" stroke="#666" stroke-dasharray="4 3"/>'
body += '<path d="M180 12V128" stroke="#ccc"/>'
figure("pairing.svg", 135, body)
print("representation ok")
