import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]

wagons = torch.tensor([0., 1., 2.])
wait = torch.tensor([1., 2., 6.])
X = torch.stack([torch.ones(3), wagons], dim=1)
w = torch.linalg.lstsq(X, wait[:, None]).solution[:, 0]
misses = wait - X @ w
print(w, misses, X.T @ misses)

walk = torch.zeros(2)
for step in range(400):
    walk -= 0.2 * 2 / 3 * X.T @ (X @ walk - wait)
print(walk)

close = lambda a, b, tol=1e-5: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
close(w, [0.5, 2.5]); close(misses, [0.5, -1, 0.5]); close(X.T @ misses, [0, 0]); close(walk, [0.5, 2.5], 1e-3)
assert (X.T @ X).tolist() == [[3, 3], [3, 5]] and (X.T @ wait).tolist() == [9, 14]
close(misses.square().sum(), 1.5); close(w @ torch.tensor([1., 3.]), 8)

# The gradient formula agrees with autograd at an arbitrary point.
v = torch.tensor([0.3, -1.2], requires_grad=True)
(X @ v - wait).square().mean().backward()
close(v.grad, 2 / 3 * X.T @ (X @ v.detach() - wait))

# Distance alone picks up the time of the stops.
km, stops = torch.tensor([1., 2., 3., 4.]), torch.tensor([0., 1., 1., 2.])
time = 2 * km + 3 * stops
assert time.tolist() == [2, 7, 9, 14]
one = torch.ones(4)
fit = lambda *c, t=time: torch.linalg.lstsq(torch.stack(c, 1), t[:, None]).solution[:, 0]
print("alone", fit(one, km), "both", fit(one, km, stops))
close(fit(one, km)[1], 3.8, 1e-4); close(fit(one, km, stops), [0, 2, 3], 1e-4)

# Without the offset, with other units, and with a random feature.
s = (wagons @ wait / (wagons @ wagons)).item()
close(s, 2.8); close((wait - s * wagons).square().sum(), 1.8)
close(fit(torch.ones(3), wagons / 12, t=wait), [0.5, 30], 1e-4)
torch.manual_seed(0)
F, t = torch.randn(30, 3, dtype=torch.double), torch.randn(30, dtype=torch.double)
sse = lambda A: (t - A @ torch.linalg.lstsq(A, t[:, None]).solution[:, 0]).square().sum()
assert sse(torch.cat([F, torch.randn(30, 1, dtype=torch.double)], 1)) < sse(F)

# Spread of the slope under noise of standard deviation one.
noise = torch.randn(200000, 3, dtype=torch.double)
P = torch.linalg.pinv(X.double())
slopes = noise @ P[1]
close(slopes.var(), 1 / ((wagons - 1).square().sum().item()), 0.01)
close(torch.linalg.inv(X.T @ X)[1, 1], 0.5)

# Prediction prompt: the last wait becomes 9.
print("moved", fit(torch.ones(3), wagons, t=torch.tensor([1., 2., 9.])))
close(fit(torch.ones(3), wagons, t=torch.tensor([1., 2., 9.])), [0, 4], 1e-4)

# Omitted feature, step limit, duplicated rows and the Gauss-Markov identity.
close(fit(one, km, t=stops)[1], 0.6, 1e-4)
close(2 / torch.linalg.eigvalsh(2 / 3 * X.T @ X)[-1], 0.419, 5e-4)
twice, wait2 = X.double().repeat(2, 1), wait.double().repeat(2)
close(torch.linalg.pinv(twice) @ wait2, [0.5, 2.5]); close(torch.linalg.inv(twice.T @ twice), torch.linalg.inv(X.double().T @ X.double()) / 2)
D = torch.tensor([[1., -2., 1.], [0.5, -1., 0.5]], dtype=torch.double)  # rows orthogonal to both columns
A = P + D
close(D @ X.double(), [[0, 0], [0, 0]]); close(A @ A.T, torch.linalg.inv(X.double().T @ X.double()) + D @ D.T)

Y = lambda m: f"{190 - 20 * m:.0f}"
fig = {"y0": Y(0.5), "y1": Y(3), "y2": Y(5.5), "y3": Y(8), "t0": Y(1), "t1": Y(2), "t2": Y(6)}
page = (ROOT / "book/chapters/linear.mdx").read_text()
assert all(p in page for p in fig.values())

# Reproducible orthogonal projection schematic (public/figures/linear/projection.svg).

def build_projection_svg() -> str:
    # Two linearly independent columns in R^3 spanning the z=0 plane, and a target y above it.
    P = torch.tensor([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0]], dtype=torch.double)
    y_vec = torch.tensor([1.55, 0.95, 1.75], dtype=torch.double)
    w_proj = torch.linalg.lstsq(P, y_vec[:, None]).solution[:, 0]
    y_hat = P @ w_proj
    resid = y_vec - y_hat
    close(P.T @ resid, [0.0, 0.0])

    # Oblique 3D -> 2D projection.
    ox, oy, scale = 96.0, 190.0, 74.0
    def proj(v):
        x, y, z = float(v[0]), float(v[1]), float(v[2])
        return ox + scale * (x + 0.52 * y), oy - scale * (0.82 * z + 0.34 * y)

    def pt(v):
        px, py = proj(v)
        return f"{px:.1f},{py:.1f}"

    plane_corners = [
        torch.tensor([-0.6, -0.3, 0.0], dtype=torch.double),
        torch.tensor([2.35, -0.3, 0.0], dtype=torch.double),
        torch.tensor([2.35, 1.65, 0.0], dtype=torch.double),
        torch.tensor([-0.6, 1.65, 0.0], dtype=torch.double),
    ]
    zero = torch.zeros(3, dtype=torch.double)
    x1_end = torch.tensor([1.0, 0.0, 0.0], dtype=torch.double)
    x2_end = torch.tensor([0.0, 1.0, 0.0], dtype=torch.double)

    # True right-angle marker at y_hat in the span of (-y_hat, resid).
    u_dir = -y_hat / torch.linalg.norm(y_hat)
    v_dir = resid / torch.linalg.norm(resid)
    s = 0.16
    ra1 = y_hat + s * u_dir
    ra2 = ra1 + s * v_dir
    ra3 = y_hat + s * v_dir

    px0, py0 = proj(zero)
    px_y, py_y = proj(y_vec)
    px_h, py_h = proj(y_hat)
    px_x1, py_x1 = proj(x1_end)
    px_x2, py_x2 = proj(x2_end)
    px_lbl, py_lbl = proj(torch.tensor([2.05, 1.25, 0.0], dtype=torch.double))
    px_ym, py_ym = proj(0.55 * y_vec)
    px_hm, py_hm = proj(0.62 * y_hat)
    px_rm, py_rm = proj(y_hat + 0.52 * resid)

    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 250" font-family="IBM Plex Sans, sans-serif" font-size="12" fill="#1a1a1a">',
        '  <defs>',
        '    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '      <path d="M0 1 L10 5 L0 9 z" fill="#1a1a1a"/>',
        '    </marker>',
        '    <marker id="arr-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '      <path d="M0 1 L10 5 L0 9 z" fill="#2563b0"/>',
        '    </marker>',
        '  </defs>',
        '  <rect width="360" height="250" fill="#fff"/>',
        '',
        '  <!-- Column-space plane col(X) -->',
        f'  <polygon points="{" ".join(pt(c) for c in plane_corners)}" fill="#f0f4f8" stroke="#666" stroke-width="1.2"/>',
        f'  <text x="{px_lbl:.1f}" y="{py_lbl:.1f}" text-anchor="middle" font-size="12" fill="#555">col(X)</text>',
        '',
        '  <!-- Basis vectors x1, x2 -->',
        f'  <line x1="{px0:.1f}" y1="{py0:.1f}" x2="{px_x1:.1f}" y2="{py_x1:.1f}" stroke="#555" stroke-width="1.4" marker-end="url(#arr)"/>',
        f'  <text x="{px_x1 - 4:.1f}" y="{py_x1 + 14:.1f}" font-size="11" fill="#555">x₁</text>',
        f'  <line x1="{px0:.1f}" y1="{py0:.1f}" x2="{px_x2:.1f}" y2="{py_x2:.1f}" stroke="#555" stroke-width="1.4" marker-end="url(#arr)"/>',
        f'  <text x="{px_x2 - 18:.1f}" y="{py_x2 + 2:.1f}" font-size="11" fill="#555">x₂</text>',
        '',
        '  <!-- Origin dot -->',
        f'  <circle cx="{px0:.1f}" cy="{py0:.1f}" r="3" fill="#1a1a1a"/>',
        f'  <text x="{px0 - 14:.1f}" y="{py0 + 8:.1f}" font-size="11">0</text>',
        '',
        '  <!-- Target vector y -->',
        f'  <line x1="{px0:.1f}" y1="{py0:.1f}" x2="{px_y:.1f}" y2="{py_y:.1f}" stroke="#1a1a1a" stroke-width="2" marker-end="url(#arr)"/>',
        f'  <text x="{px_ym - 14:.1f}" y="{py_ym - 4:.1f}" font-size="13" font-weight="600">y</text>',
        '',
        '  <!-- Projection vector y_hat = Xw -->',
        f'  <line x1="{px0:.1f}" y1="{py0:.1f}" x2="{px_h:.1f}" y2="{py_h:.1f}" stroke="#2563b0" stroke-width="2" marker-end="url(#arr-b)"/>',
        f'  <text x="{px_hm + 6:.1f}" y="{py_hm + 16:.1f}" font-size="12" font-weight="600" fill="#2563b0">ŷ = Xw</text>',
        '',
        '  <!-- Residual segment y - Xw (orthogonal to col(X), dashed) -->',
        f'  <line x1="{px_h:.1f}" y1="{py_h:.1f}" x2="{px_y:.1f}" y2="{py_y:.1f}" stroke="#c2571a" stroke-width="1.8" stroke-dasharray="5 3"/>',
        f'  <text x="{px_rm + 10:.1f}" y="{py_rm:.1f}" font-size="12" fill="#c2571a">y − Xw</text>',
        f'  <text x="{px_rm + 10:.1f}" y="{py_rm + 14:.1f}" font-size="10" fill="#c2571a">(residual)</text>',
        '',
        '  <!-- Projected right-angle marker at foot -->',
        f'  <polyline points="{pt(ra1)} {pt(ra2)} {pt(ra3)}" fill="none" stroke="#1a1a1a" stroke-width="1.2"/>',
        '',
        '  <!-- Foot and target dots -->',
        f'  <circle cx="{px_h:.1f}" cy="{py_h:.1f}" r="3" fill="#2563b0"/>',
        f'  <circle cx="{px_y:.1f}" cy="{py_y:.1f}" r="3" fill="#1a1a1a"/>',
        '',
        '  <!-- Caption summary inside SVG -->',
        '  <text x="180" y="232" text-anchor="middle" font-size="11" fill="#555">Xᵀ(y − Xw) = 0  ⟺  residual orthogonal to every column</text>',
        '</svg>',
        '',
    ])

svg_path = ROOT / "public/figures/linear/projection.svg"
svg_text = build_projection_svg()
if "--write" in sys.argv:
    svg_path.write_text(svg_text, encoding="utf-8")
else:
    assert svg_path.read_text(encoding="utf-8") == svg_text, (
        "public/figures/linear/projection.svg is out of date; run checks/linear.py --write"
    )
