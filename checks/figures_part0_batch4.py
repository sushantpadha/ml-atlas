"""Generate original SVG figures for Part 0 batch 4 (#5):

- public/figures/mle/buja-regressor-distribution.svg
- public/figures/mle/kunstner-empirical-fisher.svg

Pure Python standard library; deterministic seed; no external datasets.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MLE_DIR = ROOT / "public" / "figures" / "mle"


def write_buja_svg() -> None:
    """Exact population OLS lines under two Gaussian input densities."""
    xs = [-2.0 + 6.0 * i / 400 for i in range(401)]
    dx = xs[1] - xs[0]

    def normal_pdf(x: float, mu: float, sigma: float) -> float:
        return math.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * math.sqrt(2.0 * math.pi))

    def fit_line(mu_fn, dist_mu: float, dist_sigma: float) -> tuple[float, float]:
        ws = [normal_pdf(x, dist_mu, dist_sigma) * dx for x in xs]
        wsum = sum(ws)
        mx = sum(w * x for w, x in zip(ws, xs)) / wsum
        my = sum(w * mu_fn(x) for w, x in zip(ws, xs)) / wsum
        cov = sum(w * (x - mx) * (mu_fn(x) - my) for w, x in zip(ws, xs)) / wsum
        var = sum(w * (x - mx) ** 2 for w, x in zip(ws, xs)) / wsum
        slope = cov / var
        intercept = my - slope * mx
        return intercept, slope

    curved = lambda x: 0.22 * (x + 0.6) ** 2 + 0.6
    linear = lambda x: 0.72 * x + 2.0

    # Shared coordinate box for each panel
    pw, ph = 360.0, 170.0
    ml, mr = 44.0, 20.0
    x_min, x_max = -2.0, 4.0
    y_min, y_max = 0.0, 5.6

    def map_x(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * pw

    def map_y(y: float, y0: float) -> float:
        return y0 + ph - (y - y_min) / (y_max - y_min) * ph

    def poly(pts: list[tuple[float, float]]) -> str:
        return " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)

    lines: list[str] = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 430" '
        'font-family="IBM Plex Sans, sans-serif" font-size="10" fill="#1a1a1a">',
        '  <defs>',
        '    <marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">',
        '      <path d="M 0 1 L 7 4 L 0 7 z" fill="#475569"/>',
        '    </marker>',
        '  </defs>',
        '  <rect width="430" height="430" fill="#fff"/>',
    ]

    panels = [
        ("Curved mean function: different input densities give different lines", curved, 28.0),
        ("Linear mean function: both input densities give the same line", linear, 236.0),
    ]
    dists = [(-0.4, 0.55, "#2563b0"), (2.1, 0.55, "#ea580c")]

    for title, mu_fn, y0 in panels:
        lines.append(f'  <text x="{ml + pw / 2:.1f}" y="{y0 - 8:.1f}" text-anchor="middle" font-size="10.5" font-weight="600">{title}</text>')
        lines.append(f'  <rect x="{ml:.1f}" y="{y0:.1f}" width="{pw:.1f}" height="{ph:.1f}" fill="none" stroke="#1a1a1a" stroke-width="1"/>')
        lines.append(f'  <text x="{ml - 14:.1f}" y="{y0 + ph / 2:.1f}" text-anchor="middle" font-size="10" transform="rotate(-90 {ml - 14:.1f} {y0 + ph / 2:.1f})">Y</text>')
        lines.append(f'  <text x="{ml + pw / 2:.1f}" y="{y0 + ph + 16:.1f}" text-anchor="middle" font-size="10">X</text>')

        # True mean curve
        curve_pts = [(map_x(x), map_y(mu_fn(x), y0)) for x in xs if y_min <= mu_fn(x) <= y_max]
        lines.append(f'  <polyline points="{poly(curve_pts)}" fill="none" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>')
        lx, ly = map_x(-1.65), map_y(mu_fn(-1.65) + 0.55, y0)
        lines.append(f'  <text x="{lx:.1f}" y="{ly:.1f}" font-size="9.5" fill="#475569">Y = μ(X)</text>')

        # Two Gaussian input densities along the bottom + arrows + exact OLS lines
        base_y = map_y(0.18, y0)
        lines.append(f'  <line x1="{ml:.1f}" y1="{base_y:.1f}" x2="{ml + pw:.1f}" y2="{base_y:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        for d_mu, d_sigma, color in dists:
            d_pts = [
                (map_x(x), base_y - 42.0 * normal_pdf(x, d_mu, d_sigma))
                for x in xs
                if abs(x - d_mu) <= 3.2 * d_sigma
            ]
            lines.append(f'  <polyline points="{poly(d_pts)}" fill="none" stroke="{color}" stroke-width="1.4"/>')
            ax = map_x(d_mu)
            ay_start = base_y - 42.0 * normal_pdf(d_mu, d_mu, d_sigma) - 2.0
            ay_end = map_y(mu_fn(d_mu), y0) + 5.0
            if ay_end < ay_start:
                lines.append(
                    f'  <line x1="{ax:.1f}" y1="{ay_start:.1f}" x2="{ax:.1f}" y2="{ay_end:.1f}" '
                    f'stroke="#475569" stroke-width="1" marker-end="url(#arr)"/>'
                )
            b0, b1 = fit_line(mu_fn, d_mu, d_sigma)
            x1 = max(x_min + 0.15, d_mu - 1.65)
            x2 = min(x_max - 0.15, d_mu + 1.65)
            lines.append(
                f'  <line x1="{map_x(x1):.1f}" y1="{map_y(b0 + b1 * x1, y0):.1f}" '
                f'x2="{map_x(x2):.1f}" y2="{map_y(b0 + b1 * x2, y0):.1f}" '
                f'stroke="{color}" stroke-width="2.1" stroke-linecap="round"/>'
            )

    lines.append("</svg>")
    (MLE_DIR / "buja-regressor-distribution.svg").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_kunstner_svg() -> None:
    """2x2 synthetic linear least-squares comparison: Dataset, GD, NGD, EF."""
    rng = random.Random(190512558)
    n = 180
    xs: list[float] = []
    ys: list[float] = []
    theta_true, b_true = 1.15, 0.35
    for _ in range(n):
        # Asymmetric / skewed input cluster creates strong curvature mismatch in EF
        u = rng.random()
        if u < 0.72:
            x = rng.gauss(-0.8, 0.45)
        else:
            x = rng.gauss(0.9, 1.05)
        y = theta_true * x + b_true + rng.gauss(0.0, 0.22)
        xs.append(x)
        ys.append(y)

    # Exact OLS solution
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    t_star = sxy / sxx
    b_star = my - t_star * mx

    def loss(t: float, b: float) -> float:
        return 0.5 * sum((t * x + b - y) ** 2 for x, y in zip(xs, ys)) / n

    def grad(t: float, b: float) -> tuple[float, float]:
        gt = sum((t * x + b - y) * x for x, y in zip(xs, ys)) / n
        gb = sum((t * x + b - y) for x, y in zip(xs, ys)) / n
        return gt, gb

    # Constant Gauss-Newton / Fisher matrix for linear least squares
    h11 = sum(x * x for x in xs) / n
    h12 = sum(x for x in xs) / n
    h22 = 1.0
    h_det = h11 * h22 - h12 * h12

    def solve_2x2(a11: float, a12: float, a22: float, g1: float, g2: float) -> tuple[float, float]:
        det = a11 * a22 - a12 * a12
        return (a22 * g1 - a12 * g2) / det, (-a12 * g1 + a11 * g2) / det

    def direction(kind: str, t: float, b: float) -> tuple[float, float]:
        g1, g2 = grad(t, b)
        if kind == "GD":
            return -g1, -g2
        if kind == "NGD":
            d1, d2 = solve_2x2(h11, h12, h22, g1, g2)
            return -d1, -d2
        # Empirical Fisher: mean outer product of per-sample gradients
        f11 = f12 = f22 = 0.0
        for x, y in zip(xs, ys):
            r = t * x + b - y
            s1, s2 = r * x, r
            f11 += s1 * s1
            f12 += s1 * s2
            f22 += s2 * s2
        eps = 1e-4
        d1, d2 = solve_2x2(f11 / n + eps, f12 / n, f22 / n + eps, g1, g2)
        return -d1, -d2

    def integrate(kind: str, t0: float, b0: float, steps: int = 240, step_size: float = 0.028) -> list[tuple[float, float]]:
        t, b = t0, b0
        path = [(t, b)]
        for _ in range(steps):
            d1, d2 = direction(kind, t, b)
            norm = math.hypot(d1, d2)
            if norm < 1e-6:
                break
            dt = step_size * min(1.0, math.hypot(t - t_star, b - b_star) / 0.12)
            t += dt * d1 / norm
            b += dt * d2 / norm
            path.append((t, b))
            if math.hypot(t - t_star, b - b_star) < 0.03:
                path.append((t_star, b_star))
                break
        return path

    # Parameter window centered on optimum
    t_min, t_max = t_star - 1.5, t_star + 1.5
    b_min, b_max = b_star - 1.5, b_star + 1.5
    starts = [
        (t_star - 1.15, b_star + 0.55),
        (t_star - 0.1, b_star + 1.15),
        (t_star + 1.15, b_star + 0.5),
        (t_star - 0.45, b_star - 1.1),
    ]

    pw, ph = 185.0, 175.0
    gap_x, gap_y = 22.0, 34.0
    ox, oy = 18.0, 26.0

    lines: list[str] = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 428 436" '
        'font-family="IBM Plex Sans, sans-serif" font-size="10" fill="#1a1a1a">',
        '  <rect width="428" height="436" fill="#fff"/>',
    ]

    # Panel 1: Dataset
    dx0, dy0 = ox, oy
    xmin, xmax = min(xs) - 0.25, max(xs) + 0.25
    ymin, ymax = min(ys) - 0.35, max(ys) + 0.35
    mx_d = lambda x: dx0 + (x - xmin) / (xmax - xmin) * pw
    my_d = lambda y: dy0 + ph - (y - ymin) / (ymax - ymin) * ph

    lines.append(f'  <text x="{dx0 + pw / 2:.1f}" y="{dy0 - 8:.1f}" text-anchor="middle" font-size="11" font-weight="600">Dataset</text>')
    lines.append(f'  <rect x="{dx0:.1f}" y="{dy0:.1f}" width="{pw:.1f}" height="{ph:.1f}" fill="#fff" stroke="#1a1a1a" stroke-width="1"/>')
    for x, y in zip(xs, ys):
        lines.append(f'  <circle cx="{mx_d(x):.1f}" cy="{my_d(y):.1f}" r="1.5" fill="#2563b0" fill-opacity="0.55"/>')
    lines.append(
        f'  <line x1="{mx_d(xmin + 0.1):.1f}" y1="{my_d(t_star * (xmin + 0.1) + b_star):.1f}" '
        f'x2="{mx_d(xmax - 0.1):.1f}" y2="{my_d(t_star * (xmax - 0.1) + b_star):.1f}" '
        f'stroke="#1a1a1a" stroke-width="2" stroke-dasharray="5 3"/>'
    )
    lines.append(f'  <text x="{dx0 + 8:.1f}" y="{dy0 + 16:.1f}" font-size="9" fill="#334155">-- y = θx + b</text>')

    # Panels 2, 3, 4: GD, NGD, EF
    specs = [
        ("GD", ox + pw + gap_x, oy, "#2563b0", "GD"),
        ("NGD", ox, oy + ph + gap_y, "#d97706", "NGD"),
        ("EF", ox + pw + gap_x, oy + ph + gap_y, "#be123c", "EF"),
    ]
    for kind, px0, py0, color, title in specs:
        mt = lambda t: px0 + (t - t_min) / (t_max - t_min) * pw
        mb = lambda b: py0 + ph - (b - b_min) / (b_max - b_min) * ph
        lines.append(f'  <text x="{px0 + pw / 2:.1f}" y="{py0 - 8:.1f}" text-anchor="middle" font-size="11" font-weight="600">{title}</text>')
        lines.append(f'  <rect x="{px0:.1f}" y="{py0:.1f}" width="{pw:.1f}" height="{ph:.1f}" fill="#fff" stroke="#1a1a1a" stroke-width="1"/>')
        lines.append(f'  <clipPath id="clip-{kind}"><rect x="{px0:.1f}" y="{py0:.1f}" width="{pw:.1f}" height="{ph:.1f}"/></clipPath>')
        lines.append(f'  <g clip-path="url(#clip-{kind})">')

        # Normalized vector field arrows
        grid_n = 11
        for i in range(grid_n):
            for j in range(grid_n):
                t = t_min + (i + 0.5) / grid_n * (t_max - t_min)
                b = b_min + (j + 0.5) / grid_n * (b_max - b_min)
                d1, d2 = direction(kind, t, b)
                norm = math.hypot(d1, d2)
                if norm < 1e-9:
                    continue
                u1, u2 = d1 / norm, d2 / norm
                x1, y1 = mt(t), mb(b)
                x2, y2 = x1 + u1 * 10.0, y1 - u2 * 10.0
                lines.append(f'    <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#94a3b8" stroke-width="0.9"/>')
                lines.append(f'    <circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.1" fill="#64748b"/>')

        # Trajectories
        for t0, b0 in starts:
            path = integrate(kind, t0, b0)
            pts = " ".join(f"{mt(t):.1f},{mb(b):.1f}" for t, b in path)
            lines.append(f'    <polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')
            lines.append(f'    <circle cx="{mt(t0):.1f}" cy="{mb(b0):.1f}" r="3.4" fill="#1a1a1a"/>')

        # Optimum star
        sx, sy = mt(t_star), mb(b_star)
        star_pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            r = 6.5 if k % 2 == 0 else 2.8
            star_pts.append(f"{sx + r * math.cos(ang):.1f},{sy + r * math.sin(ang):.1f}")
        lines.append(f'    <polygon points="{" ".join(star_pts)}" fill="#1a1a1a" stroke="#fff" stroke-width="0.8"/>')
        lines.append("  </g>")

    lines.append(
        '  <text x="214" y="424" text-anchor="middle" font-size="8.5" fill="#64748b">'
        'Synthetic linear least squares: GD curves, NGD goes straight to the optimum (★), EF detours.</text>'
    )
    lines.append("</svg>")
    (MLE_DIR / "kunstner-empirical-fisher.svg").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    MLE_DIR.mkdir(parents=True, exist_ok=True)
    write_buja_svg()
    write_kunstner_svg()
    print("Wrote buja-regressor-distribution.svg and kunstner-empirical-fisher.svg")
