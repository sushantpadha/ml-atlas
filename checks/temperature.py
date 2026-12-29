import math
import sys
from pathlib import Path
import torch

s = torch.tensor([0.8, 0.6, 0.1], dtype=torch.double)


def grad(tau, target):
    y = torch.zeros(3, dtype=torch.double)
    y[target] = 1
    return (torch.softmax(s / tau, 0) - y) / tau


for tau in (0.05, 0.1, 1.0):
    for target in (0, 1):
        v = s.clone().requires_grad_()
        (torch.logsumexp(v / tau, 0) - v[target] / tau).backward()
        torch.testing.assert_close(v.grad, grad(tau, target))
        print(tau, target, torch.softmax(s / tau, 0).tolist(), grad(tau, target).tolist(), grad(tau, target).norm().item())

table = {(1.0, 0): 0.70, (1.0, 1): 0.81, (0.1, 0): 1.69, (0.1, 1): 12.45}
for (tau, target), want in table.items():
    assert abs(grad(tau, target).norm().item() - want) < 0.006, (tau, target, grad(tau, target).norm())
ceiling = 1 / (1 + 255 * math.exp(-2))
assert round(ceiling, 3) == 0.028 and round(-math.log(ceiling), 2) == 3.57
for tau, places, expected in [(1, 2, 1.65), (0.1, 0, 148)]:
    g = grad(tau, 0)
    assert round((g[1] / g[2]).item(), places) == expected
    torch.testing.assert_close(g[1:] / -g[0], (s[1:] / tau).softmax(0))
# Limits.
assert abs(grad(0.02, 1).norm().item() * 0.02 - math.sqrt(2)) < 1e-3
torch.testing.assert_close(grad(0.02, 0).norm().item(), math.sqrt(2) * math.exp(-10) / 0.02, rtol=1e-3, atol=0)
torch.testing.assert_close(torch.softmax(s / 1e4, 0), torch.full((3,), 1 / 3, dtype=torch.double), atol=1e-4, rtol=0)
torch.testing.assert_close(grad(1e4, 0).norm().item() * 1e4, math.sqrt(2 / 3), rtol=1e-3, atol=0)


def figure(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" font-family="sans-serif" '
           f'font-size="13" fill="#1a1a1a"><rect width="360" height="{height}" fill="#fff"/>{body}</svg>\n')
    path = Path("public/figures/temperature") / name
    if "--figures" in sys.argv:
        path.write_text(svg)
    assert path.read_text() == svg, f"rerun with --figures: {path}"


X = lambda t: 50 + 300 * (t - 0.02) / 0.98
Y = lambda v: 200 - 34 * (math.log10(v) + 3)
body = '<path d="M50 200H350M50 200V25" stroke="#888" fill="none"/>'
for e, label in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
    body += f'<text x="43" y="{Y(10 ** e) + 4:.1f}" text-anchor="end">{label}</text>'
    body += f'<path d="M50 {Y(10 ** e):.1f}H350" stroke="#eee"/>'
for t in (0.02, 0.25, 0.5, 0.75, 1.0):
    body += f'<text x="{X(t):.1f}" y="218" text-anchor="middle">{t:g}</text>'
for target, colour, dash in ((0, "#2563b0", "none"), (1, "#c2620a", "7 4")):
    pts = " ".join(f"{X(t):.1f},{Y(grad(t, target).norm().item()):.1f}"
                   for t in torch.linspace(0.02, 1, 197, dtype=torch.double).tolist())
    body += f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="2.5" stroke-dasharray="{dash}"/>'
body += '<text x="115" y="42" fill="#c2620a">target is the 0.6 score (ranked second)</text>'
body += '<text x="115" y="180" fill="#2563b0">target is the 0.8 score (ranked first)</text>'
body += '<text x="8" y="16">Gradient norm, log scale</text><text x="200" y="238" text-anchor="middle">Temperature tau</text>'
figure("gradient-norm.svg", 248, body)
print("temperature ok")
