import sys
from pathlib import Path
import torch

torch.manual_seed(0)
x = torch.cat([torch.linspace(-1, 1, 100, dtype=torch.double), torch.tensor([8.0], dtype=torch.double)])
Q = 7


def quant(v, A):
    s = A / Q
    return s * torch.clamp(torch.round(v / s), -Q, Q)


def parts(A):
    e = (x - quant(x, A)) ** 2
    inside = x.abs() <= A
    # In range the error is rounding, and outside it is mostly clipping.
    assert ((x - quant(x, A))[inside].abs() <= A / Q / 2 + 1e-12).all()
    assert torch.allclose(e[~inside], (x[~inside].abs() - A) ** 2)
    return e[inside].sum().item() / len(x), e[~inside].sum().item() / len(x)


grid = torch.linspace(1, 8, 7001, dtype=torch.double).tolist()
total = [sum(parts(a)) for a in grid]
best = grid[min(range(len(grid)), key=total.__getitem__)]
assert abs(best - 6.512) < 0.002
for A, want in ((8, (0.121, 0)), (best, (0.066, 0.022)), (1, (0.0017, 0.485))):
    got = parts(A)
    assert all(abs(g - w) < 0.0006 for g, w in zip(got, want)), (A, got)

# At A = 8 the bulk uses three levels.
assert len(torch.unique(quant(x[:100], 8))) == 3

# Even-error model for n0 in-range values and one outlier, against the sweep.
star = lambda n0, m, q: m / (1 + n0 / (12 * q * q))
assert round(star(100, 8, 7), 1) == 6.8 and round(star(100, 8, 127), 3) == 7.996
fine = torch.linspace(7, 8, 1001, dtype=torch.double).tolist()
mse8 = [((x - a / 127 * torch.clamp(torch.round(x * 127 / a), -127, 127)) ** 2).mean().item() for a in fine]
assert min(mse8) > 0.99 * mse8[-1]  # clipping gains under one percent at 8 bits

# Held-out activations through two linear layers.
n = 2000
held = torch.rand(n, 101, dtype=torch.double) * 2 - 1
held[:, 100] = 8 * (0.9 + 0.2 * torch.rand(n, dtype=torch.double))
W = torch.randn(16, 101, dtype=torch.double) / 101**0.5


def layer_error(V, A):
    ref = held @ V.T
    return (((held - quant(held, A)) @ V.T).pow(2).mean().sqrt() / ref.pow(2).mean().sqrt()).item()


V = W.clone()
V[:, 100] *= 5
results = [layer_error(W, 8), layer_error(W, best), layer_error(V, 8), layer_error(V, best)]
print([round(r, 3) for r in results])
for got, want in zip(results, (0.417, 0.337, 0.124, 0.208)):
    assert abs(got - want) < 0.001

# Two channels, one scale or two.
c1 = torch.linspace(-1, 1, 100, dtype=torch.double)
shared = ((c1 - quant(c1, 8)) ** 2).mean().item()
own = ((c1 - quant(c1, 1)) ** 2).mean().item()
assert abs(shared - 0.122) < 0.001 and abs(own - 0.0017) < 0.0001, (shared, own)

# Affine grid: in-range error is at most s/2.
s, z = 0.1, 3
v = torch.linspace(-s * z, s * (15 - z), 1000, dtype=torch.double)
hat = s * (torch.clamp(torch.round(v / s) + z, 0, 15) - z)
assert (v - hat).abs().max() <= s / 2 + 1e-12


def figure():
    X = lambda a: 50 + 300 * (a - 1) / 7
    Y = lambda v: 200 - 340 * v
    body = '<path d="M50 200H350M50 200V25" stroke="#888" fill="none"/>'
    for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        body += f'<text x="43" y="{Y(v) + 4:.1f}" text-anchor="end">{v:g}</text><path d="M50 {Y(v):.1f}H350" stroke="#eee"/>'
    for a in (1, 2, 4, 6, 8):
        body += f'<text x="{X(a):.1f}" y="218" text-anchor="middle">{a}</text>'
    pts = [(a, parts(a)) for a in grid[::10]]
    for index, colour, dash in ((0, "#2563b0", "none"), (1, "#c2620a", "7 4"), (2, "#1a1a1a", "2 3")):
        line = " ".join(f"{X(a):.1f},{Y(sum(p) if index == 2 else p[index]):.1f}" for a, p in pts)
        body += f'<polyline points="{line}" fill="none" stroke="{colour}" stroke-width="2" stroke-dasharray="{dash}"/>'
    body += f'<circle cx="{X(best):.1f}" cy="{Y(min(total)):.1f}" r="4"/>'
    body += f'<text x="{X(best):.1f}" y="{Y(min(total)) - 40:.1f}" text-anchor="middle">best A = {best:.1f}</text>'
    body += '<text x="150" y="42" fill="#c2620a">tail (dashed)</text>'
    body += '<text x="150" y="60" fill="#2563b0">in range (solid)</text>'
    body += '<text x="150" y="78">total (dotted)</text>'
    body += '<text x="8" y="16">Mean squared error</text><text x="200" y="238" text-anchor="middle">Clipping threshold A</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 248" font-family="sans-serif" font-size="13" '
            f'fill="#1a1a1a"><rect width="360" height="248" fill="#fff"/>{body}</svg>\n')


path = Path("public/figures/ptq/clip-sweep.svg")
svg = figure()
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("ptq ok")
