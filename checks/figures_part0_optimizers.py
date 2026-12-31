#!/usr/bin/env python3
"""Generate original reproducible SVG replacements for sgd and adam figures (issue #5).

Outputs 11 self-contained SVGs (leaving public/figures/sgd/steps-vs-batch.webp,
which is verified CC BY 4.0 from JMLR v20/18-789):

sgd (5 replaced):
  - sg-vs-lbfgs.svg            (qualitative schematic)
  - halving-steps.svg          (exact stagewise contraction bound, BCN eq. 4)
  - error-vs-batch.svg         (exact reported ImageNet means ± 2 SD, Goyal 2017)
  - optimal-rate-vs-batch.svg  (exact noise-scale saturation curve, McCandlish eq. 9)
  - heavy-ball-cycle.svg       (exact simulation of Lessard et al. 2016 3-cycle)

adam (6 replaced):
  - adam-vs-amsgrad.svg        (exact simulation of Reddi et al. 2018 1D counterexample)
  - decay-grid.svg             (qualitative schematic of Adam+L2 vs AdamW heat maps)
  - warmup-gpt2.svg            (qualitative 4-panel schematic of Kosson et al. 2024)
  - rare-classes.svg           (qualitative schematic of token-frequency loss curves)
  - adaptive-generalisation.svg (exact reported CIFAR-10 test errors, Wilson et al. 2017)
  - tuning-ranking.svg         (qualitative schematic of Choi et al. 2019 tuning gap)
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "public" / "figures"

STYLE = (
    'font-family="IBM Plex Sans, system-ui, sans-serif" '
    'font-size="11" fill="#1a1a1a"'
)


def _svg_open(w: int, h: int, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'{STYLE} role="img" aria-label="{title}">\n'
        f'  <rect width="{w}" height="{h}" rx="4" fill="#ffffff"/>\n'
    )


def _write(rel_path: str, content: str) -> None:
    out = FIG / rel_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# SGD figures
# ---------------------------------------------------------------------------

def sg_vs_lbfgs_svg() -> str:
    w, h = 460, 260
    ml, mr, mt, mb = 56, 22, 34, 42
    pw, ph = w - ml - mr, h - mt - mb

    def sx(x: float) -> float:
        return ml + (x / 20.0) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - y) * ph

    sgd_pts = []
    lbfgs_pts = []
    for i in range(101):
        x = 20.0 * i / 100
        # Qualitative trajectories matching caption: SGD drops earlier, L-BFGS catches up
        y_sgd = 0.08 + 0.84 * math.exp(-0.55 * x) + 0.06 * math.exp(-0.10 * x)
        y_lb = 0.04 + 0.90 * math.exp(-0.22 * (x ** 1.18))
        sgd_pts.append(f"{sx(x):.2f},{sy(min(0.98, y_sgd)):.2f}")
        lbfgs_pts.append(f"{sx(x):.2f},{sy(min(0.98, y_lb)):.2f}")

    out = [_svg_open(w, h, "Qualitative schematic comparing early SGD progress with later L-BFGS catch-up on RCV1")]
    out.append(f'  <text x="{w / 2:.1f}" y="19" text-anchor="middle" font-size="11.5" font-weight="600">Qualitative schematic: early SGD vs. batch L-BFGS (RCV1)</text>\n')
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = sy(frac)
        stroke = "#444444" if frac == 0 else "#e5e9f0"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
    for xv in (0, 5, 10, 15, 20):
        x = sx(xv)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#f1f4f8" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 15}" text-anchor="middle" fill="#444444">{xv}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    out.append(f'  <polyline fill="none" stroke="#c2410c" stroke-width="2.4" points="{" ".join(sgd_pts)}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" stroke-dasharray="6 3" points="{" ".join(lbfgs_pts)}"/>\n')

    # Legend
    lx, ly = w - mr - 140, mt + 10
    out.append(f'  <rect x="{lx}" y="{ly}" width="134" height="44" rx="3" fill="#ffffff" stroke="#d9dee5"/>\n')
    out.append(f'  <line x1="{lx + 10}" y1="{ly + 15}" x2="{lx + 32}" y2="{ly + 15}" stroke="#c2410c" stroke-width="2.4"/>\n')
    out.append(f'  <text x="{lx + 38}" y="{ly + 19}" fill="#c2410c" font-weight="600">SGD</text>\n')
    out.append(f'  <line x1="{lx + 10}" y1="{ly + 32}" x2="{lx + 32}" y2="{ly + 32}" stroke="#2563b0" stroke-width="2.4" stroke-dasharray="6 3"/>\n')
    out.append(f'  <text x="{lx + 38}" y="{ly + 36}" fill="#2563b0" font-weight="600">Batch L-BFGS</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11.5">Data passes (epochs, illustrative scale)</text>\n')
    out.append(f'  <text transform="translate(18,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5">Training objective f(w) (log scale)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def halving_steps_svg() -> str:
    """Exact stagewise constant-step bound illustration: e_{k+1} = (1 - eta*mu) e_k + eta^2 L sigma^2 / 2."""
    w, h = 460, 260
    ml, mr, mt, mb = 54, 22, 30, 42
    pw, ph = w - ml - mr, h - mt - mb

    mu = 1.0
    eta0 = 0.25
    sigma2 = 1.0
    e = 1.0
    stages = []
    k = 0
    for s in range(3):
        eta = eta0 / (2 ** s)
        floor = eta * sigma2 / (2.0 * mu)
        target = 2.0 * floor
        pts = [(k, e)]
        while e > target and k < 120:
            e = (1.0 - eta * mu) * e + eta * eta * sigma2 / 2.0
            k += 1
            pts.append((k, e))
        stages.append((eta, floor, pts))

    k_max = max(p[0] for _, _, pts in stages for p in [pts[-1]])
    y_min, y_max = 0.0, 1.05

    def sx(kv: float) -> float:
        return ml + (kv / k_max) * pw

    def sy(yv: float) -> float:
        return mt + (1.0 - (yv - y_min) / (y_max - y_min)) * ph

    out = [_svg_open(w, h, "Stagewise constant-step bounds halving the step size when approaching each floor")]
    out.append(f'  <text x="{w / 2:.1f}" y="19" text-anchor="middle" font-size="11.5" font-weight="600">Stagewise step halving: bound and asymptotic floor</text>\n')
    for yv in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = sy(yv)
        stroke = "#444444" if yv == 0 else "#e5e9f0"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">{yv:g}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    colors = ["#2563b0", "#0f766e", "#c2410c"]
    for i, (eta, floor, pts) in enumerate(stages):
        col = colors[i]
        k0, k1 = pts[0][0], pts[-1][0]
        # Floor dashed line
        out.append(
            f'  <line x1="{sx(k0):.1f}" y1="{sy(floor):.1f}" x2="{sx(k_max):.1f}" y2="{sy(floor):.1f}" '
            f'stroke="{col}" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.75"/>\n'
        )
        # Stage boundary
        if i > 0:
            out.append(
                f'  <line x1="{sx(k0):.1f}" y1="{mt}" x2="{sx(k0):.1f}" y2="{h - mb}" '
                'stroke="#94a3b8" stroke-width="1" stroke-dasharray="2 3"/>\n'
            )
        # Curve
        poly = " ".join(f"{sx(kv):.2f},{sy(ev):.2f}" for kv, ev in pts)
        out.append(f'  <polyline fill="none" stroke="{col}" stroke-width="2.4" points="{poly}"/>\n')
        out.append(f'  <circle cx="{sx(k1):.1f}" cy="{sy(pts[-1][1]):.1f}" r="3.2" fill="{col}"/>\n')
        out.append(
            f'  <text x="{sx((k0 + k1) / 2):.1f}" y="{mt + 14}" text-anchor="middle" '
            f'font-size="10" font-weight="600" fill="{col}">η = {eta:g}</text>\n'
        )

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11.5">Update k (μ = 1, σ²/B = 1, switch at 2× floor)</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5">Expected gap E[f(w_k) − f*]</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def error_vs_batch_svg() -> str:
    """Exact reported ImageNet Top-1 validation error (%) from Goyal et al. (2017) table in sgd.mdx."""
    w, h = 460, 260
    ml, mr, mt, mb = 56, 22, 32, 44
    pw, ph = w - ml - mr, h - mt - mb

    # Batch size, mean, std (gradual warmup rows + 256 baseline)
    rows = [
        (256, 23.60, 0.12),
        (8192, 23.74, 0.09),
        (16384, 24.79, 0.27),
        (32768, 27.55, 0.28),
        (65536, 33.96, 0.80),
    ]
    x_min, x_max = 7.5, 16.5  # log2(B)
    y_min, y_max = 22.0, 36.5

    def sx(b: int) -> float:
        return ml + (math.log2(b) - x_min) / (x_max - x_min) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - (y - y_min) / (y_max - y_min)) * ph

    out = [_svg_open(w, h, "ImageNet top-1 validation error vs batch size with gradual warmup")]
    out.append(f'  <text x="{w / 2:.1f}" y="19" text-anchor="middle" font-size="11.5" font-weight="600">ImageNet Top-1 validation error (mean ± 2 SD, 5 runs)</text>\n')

    for yv in (22, 24, 26, 28, 30, 32, 34, 36):
        y = sy(yv)
        stroke = "#444444" if yv == 22 else "#e5e9f0"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">{yv}%</text>\n')
    for b, _, _ in rows:
        x = sx(b)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#f1f4f8" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 15}" text-anchor="middle" fill="#444444" font-size="10">{b}</text>\n')

    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    # Shaded ±2 SD band
    upper = [f"{sx(b):.2f},{sy(m + 2 * s):.2f}" for b, m, s in rows]
    lower = [f"{sx(b):.2f},{sy(m - 2 * s):.2f}" for b, m, s in reversed(rows)]
    out.append(f'  <polygon fill="#2563b0" opacity="0.18" points="{" ".join(upper + lower)}"/>\n')

    # Main curve
    line = " ".join(f"{sx(b):.2f},{sy(m):.2f}" for b, m, _ in rows)
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" points="{line}"/>\n')

    for b, m, s in rows:
        x, y = sx(b), sy(m)
        out.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="#2563b0"/>\n')
        dy = -10 if b < 65536 else -12
        anchor = "middle" if b < 65536 else "end"
        dx = 0 if b < 65536 else -4
        out.append(f'  <text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}" font-size="9.5" font-weight="600" fill="#1e3a8a">{m:.2f}%</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11.5">Batch size B (log₂ scale, gradual warmup)</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5">Top-1 validation error (%)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def optimal_rate_vs_batch_svg() -> str:
    """Exact local-quadratic noise-scale model: eta*(B) = eta_max / (1 + B_noise / B)."""
    w, h = 460, 260
    ml, mr, mt, mb = 56, 22, 32, 42
    pw, ph = w - ml - mr, h - mt - mb

    log_b_min, log_b_max = 0.0, 4.0  # B from 1 to 10^4
    log_e_min, log_e_max = -3.0, 0.2

    def sx(lb: float) -> float:
        return ml + (lb - log_b_min) / (log_b_max - log_b_min) * pw

    def sy(le: float) -> float:
        return mt + (1.0 - (le - log_e_min) / (log_e_max - log_e_min)) * ph

    b_noise = 100.0
    eta_max = 1.0
    pts = []
    for i in range(121):
        lb = log_b_min + (log_b_max - log_b_min) * i / 120
        b = 10.0 ** lb
        eta = eta_max / (1.0 + b_noise / b)
        le = math.log10(eta)
        if log_e_min <= le <= log_e_max:
            pts.append(f"{sx(lb):.2f},{sy(le):.2f}")

    out = [_svg_open(w, h, "Log-log plot of optimal constant step size vs batch size showing linear scaling then saturation")]
    out.append(f'  <text x="{w / 2:.1f}" y="19" text-anchor="middle" font-size="11.5" font-weight="600">Noise-scale model: linear scaling to saturation</text>\n')

    for lb in (0, 1, 2, 3, 4):
        x = sx(lb)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 15}" text-anchor="middle" fill="#444444">10^{lb}</text>\n')
    for le in (-3, -2, -1, 0):
        y = sy(le)
        stroke = "#444444" if le == -3 else "#d9dee5"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">10^{le}</text>\n')

    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    # Asymptotes
    out.append(
        f'  <line x1="{sx(0):.1f}" y1="{sy(-2):.1f}" x2="{sx(2.2):.1f}" y2="{sy(0.2):.1f}" '
        'stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 3"/>\n'
    )
    out.append(
        f'  <line x1="{sx(0):.1f}" y1="{sy(0):.1f}" x2="{sx(4):.1f}" y2="{sy(0):.1f}" '
        'stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 3"/>\n'
    )

    # Curve
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.6" points="{" ".join(pts)}"/>\n')

    # B_noise marker
    xb, yb = sx(2.0), sy(math.log10(0.5))
    out.append(f'  <line x1="{xb:.1f}" y1="{yb:.1f}" x2="{xb:.1f}" y2="{h - mb}" stroke="#c2410c" stroke-width="1.2" stroke-dasharray="3 3"/>\n')
    out.append(f'  <circle cx="{xb:.1f}" cy="{yb:.1f}" r="4" fill="#c2410c"/>\n')
    out.append(f'  <text x="{xb + 8:.1f}" y="{yb + 16:.1f}" fill="#c2410c" font-weight="600" font-size="10.5">B = B_noise (η = η_max / 2)</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11.5">Batch size B (normalized to B_noise = 100)</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5">Optimal rate η* / η_max</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def heavy_ball_cycle_svg() -> str:
    """Exact Lessard, Recht & Packard (2016) Figure 7 three-point cycle."""
    def fprime(x: float) -> float:
        if x < 1.0:
            return 25.0 * x
        if x < 2.0:
            return x + 24.0
        return 25.0 * x - 24.0

    def fval(x: float) -> float:
        # Antiderivative with f(0) = 0, continuous at x = 1 and x = 2
        if x < 1.0:
            return 12.5 * x * x
        f1 = 12.5
        if x < 2.0:
            return f1 + 0.5 * (x - 1.0) ** 2 + 24.0 * (x - 1.0)
        f2 = f1 + 0.5 + 24.0  # 37.0
        return f2 + 12.5 * (x - 2.0) ** 2 + 26.0 * (x - 2.0)

    # Simulate exact recurrence
    eta, beta = 1.0 / 9.0, 4.0 / 9.0
    x_prev, x_cur = 3.3, 3.3
    traj = [x_cur]
    for _ in range(200):
        x_next = x_cur - eta * fprime(x_cur) + beta * (x_cur - x_prev)
        x_prev, x_cur = x_cur, x_next
        traj.append(x_cur)
    cycle = traj[-3:]  # 3-point limit cycle

    w, h = 460, 265
    ml, mr, mt, mb = 52, 22, 30, 42
    pw, ph = w - ml - mr, h - mt - mb
    x_min, x_max = -2.4, 2.7
    y_min, y_max = -2.0, 78.0

    def sx(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - (y - y_min) / (y_max - y_min)) * ph

    out = [_svg_open(w, h, "Exact three-point limit cycle of heavy-ball momentum on Lessard et al. piecewise quadratic")]
    out.append(
        '  <defs><marker id="hb-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M0 1 L10 5 L0 9 z" fill="#c2410c"/></marker></defs>\n'
    )
    out.append(f'  <text x="{w / 2:.1f}" y="19" text-anchor="middle" font-size="11.5" font-weight="600">Heavy-ball limit cycle (η = 1/9, β = 4/9)</text>\n')

    # Breakpoints x = 1, x = 2
    for bp in (1.0, 2.0):
        out.append(f'  <line x1="{sx(bp):.1f}" y1="{mt}" x2="{sx(bp):.1f}" y2="{h - mb}" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/>\n')

    # Axes
    out.append(f'  <line x1="{ml}" y1="{sy(0):.1f}" x2="{w - mr}" y2="{sy(0):.1f}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    for xv in (-2, -1, 0, 1, 2):
        out.append(f'  <text x="{sx(xv):.1f}" y="{h - mb + 15}" text-anchor="middle" fill="#444444">{xv}</text>\n')
    for yv in (0, 20, 40, 60):
        out.append(f'  <text x="{ml - 8}" y="{sy(yv) + 4:.1f}" text-anchor="end" fill="#444444">{yv}</text>\n')

    # Curve f(x)
    pts = [f"{sx(x_min + (x_max - x_min) * i / 200):.2f},{sy(fval(x_min + (x_max - x_min) * i / 200)):.2f}" for i in range(201)]
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.3" points="{" ".join(pts)}"/>\n')

    # Arrows connecting the 3 cycle points
    c_pts = [(xc, fval(xc)) for xc in cycle]
    for i in range(3):
        x0, y0 = c_pts[i]
        x1, y1 = c_pts[(i + 1) % 3]
        px0, py0 = sx(x0), sy(y0)
        px1, py1 = sx(x1), sy(y1)
        dx, dy = px1 - px0, py1 - py0
        dist = math.hypot(dx, dy)
        if dist > 12:
            px1 -= dx / dist * 8
            py1 -= dy / dist * 8
        out.append(f'  <line x1="{px0:.1f}" y1="{py0:.1f}" x2="{px1:.1f}" y2="{py1:.1f}" stroke="#c2410c" stroke-width="1.9" marker-end="url(#hb-arr)"/>\n')

    for xc, yc in c_pts:
        px, py = sx(xc), sy(yc)
        out.append(f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#c2410c" stroke="#ffffff" stroke-width="1.2"/>\n')
        label = f"{xc:.3f}"
        off_y = -10 if xc < 1.5 else -12
        out.append(f'  <text x="{px:.1f}" y="{py + off_y:.1f}" text-anchor="middle" font-size="9.5" font-weight="600" fill="#9a3412">{label}</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11.5">x (dashed lines mark breakpoints x = 1, 2)</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5">f(x)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


# ---------------------------------------------------------------------------
# Adam figures
# ---------------------------------------------------------------------------

def _sim_reddi(steps: int = 2000, amsgrad: bool = False) -> tuple[list[float], list[float]]:
    """Exact online 1D counterexample from Reddi et al. (2018) Fig. 1."""
    beta1, beta2 = 0.9, 0.99
    eps = 1e-8
    x = 0.0
    m = 0.0
    v = 0.0
    v_hat = 0.0
    regret_sum = 0.0
    avg_regrets = []
    xs = []
    for t in range(1, steps + 1):
        g = 1010.0 if (t % 101 == 1) else -10.0
        # Regret vs x* = -1
        regret_sum += g * (x - (-1.0))
        avg_regrets.append(regret_sum / t)
        xs.append(x)

        lr = 0.5 / math.sqrt(t)
        m = beta1 * m + (1.0 - beta1) * g
        v = beta2 * v + (1.0 - beta2) * g * g
        if amsgrad:
            v_hat = max(v_hat, v)
            denom = math.sqrt(v_hat) + eps
        else:
            denom = math.sqrt(v) + eps
        x = max(-1.0, min(1.0, x - lr * m / denom))
    return avg_regrets, xs


def adam_vs_amsgrad_svg() -> str:
    steps = 1500
    ar_adam, xs_adam = _sim_reddi(steps, amsgrad=False)
    ar_ams, xs_ams = _sim_reddi(steps, amsgrad=True)

    w, h = 480, 310
    ml, mr = 54, 18
    pw = w - ml - mr
    ph = 96
    top1, top2 = 34, 166

    def sx(t: float) -> float:
        return ml + (t / steps) * pw

    out = [_svg_open(w, h, "Exact simulation of Reddi et al. 1D convex counterexample comparing Adam and AMSGrad")]
    out.append(f'  <text x="{w / 2:.1f}" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Reddi et al. (2018) 1D counterexample (β₁ = 0.9, β₂ = 0.99)</text>\n')

    # Panel 1: Average regret
    r_min, r_max = -0.2, 2.2
    def sy1(r: float) -> float:
        return top1 + (1.0 - (max(r_min, min(r_max, r)) - r_min) / (r_max - r_min)) * ph

    out.append(f'  <text x="{ml + 4}" y="{top1 - 4}" font-size="10.5" font-weight="600">Average regret R_T / T</text>\n')
    for rv in (0.0, 0.5, 1.0, 1.5, 2.0):
        y = sy1(rv)
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#e5e9f0" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 6}" y="{y + 3.5:.1f}" text-anchor="end" font-size="9.5" fill="#444444">{rv:.1f}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{top1}" x2="{ml}" y2="{top1 + ph}" stroke="#444444" stroke-width="1.1"/>\n')
    out.append(f'  <line x1="{ml}" y1="{top1 + ph}" x2="{w - mr}" y2="{top1 + ph}" stroke="#444444" stroke-width="1.1"/>\n')

    stride = 10
    p_adam_r = " ".join(f"{sx(t):.1f},{sy1(ar_adam[t]):.1f}" for t in range(0, steps, stride))
    p_ams_r = " ".join(f"{sx(t):.1f},{sy1(ar_ams[t]):.1f}" for t in range(0, steps, stride))
    out.append(f'  <polyline fill="none" stroke="#c2410c" stroke-width="2" points="{p_adam_r}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{p_ams_r}"/>\n')

    # Legend in panel 1
    out.append(f'  <line x1="{w - 150}" y1="{top1 + 10}" x2="{w - 130}" y2="{top1 + 10}" stroke="#c2410c" stroke-width="2"/>\n')
    out.append(f'  <text x="{w - 125}" y="{top1 + 14}" font-size="9.5" fill="#c2410c" font-weight="600">Adam</text>\n')
    out.append(f'  <line x1="{w - 86}" y1="{top1 + 10}" x2="{w - 66}" y2="{top1 + 10}" stroke="#2563b0" stroke-width="2"/>\n')
    out.append(f'  <text x="{w - 61}" y="{top1 + 14}" font-size="9.5" fill="#2563b0" font-weight="600">AMSGrad</text>\n')

    # Panel 2: Iterate x_t
    def sy2(xv: float) -> float:
        return top2 + (1.0 - (xv + 1.15) / 2.3) * ph

    out.append(f'  <text x="{ml + 4}" y="{top2 - 4}" font-size="10.5" font-weight="600">Online iterate x_t ∈ [−1, 1]</text>\n')
    for xv in (-1.0, 0.0, 1.0):
        y = sy2(xv)
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#e5e9f0" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 6}" y="{y + 3.5:.1f}" text-anchor="end" font-size="9.5" fill="#444444">{xv:+.0f}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{top2}" x2="{ml}" y2="{top2 + ph}" stroke="#444444" stroke-width="1.1"/>\n')
    out.append(f'  <line x1="{ml}" y1="{top2 + ph}" x2="{w - mr}" y2="{top2 + ph}" stroke="#444444" stroke-width="1.1"/>\n')

    p_adam_x = " ".join(f"{sx(t):.1f},{sy2(xs_adam[t]):.1f}" for t in range(0, steps, stride))
    p_ams_x = " ".join(f"{sx(t):.1f},{sy2(xs_ams[t]):.1f}" for t in range(0, steps, stride))
    out.append(f'  <polyline fill="none" stroke="#c2410c" stroke-width="1.8" points="{p_adam_x}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="1.8" points="{p_ams_x}"/>\n')

    for tv in (0, 500, 1000, 1500):
        out.append(f'  <text x="{sx(tv):.1f}" y="{top2 + ph + 15}" text-anchor="middle" font-size="9.5" fill="#444444">{tv}</text>\n')
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11">Step t (reproduced online simulation)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def decay_grid_svg() -> str:
    """Qualitative schematic comparing diagonal valley (Adam+L2) vs axis-aligned valley (AdamW)."""
    w, h = 480, 220
    out = [_svg_open(w, h, "Qualitative schematic of test error heat maps for Adam with L2 penalty and AdamW")]
    out.append(f'  <text x="{w / 2:.1f}" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Qualitative schematic: learning rate vs. decay heat maps</text>\n')

    cols, rows = 8, 6
    cw, ch = 22, 20
    for idx, (ox, title, coupled) in enumerate([(44, "Adam + L2 (coupled valley)", True), (266, "AdamW (axis-aligned valley)", False)]):
        oy = 44
        out.append(f'  <text x="{ox + cols * cw / 2:.1f}" y="36" text-anchor="middle" font-size="10.5" font-weight="600">{title}</text>\n')
        for r in range(rows):
            for c in range(cols):
                nx = c / (cols - 1)
                ny = r / (rows - 1)
                if coupled:
                    # Narrow diagonal valley
                    d = abs((nx + ny) - 0.95) * 2.2 + 0.15 * abs(nx - 0.5)
                else:
                    # Broader axis-aligned valley near lower-middle
                    d = ((nx - 0.55) / 0.45) ** 2 * 0.45 + ((ny - 0.55) / 0.35) ** 2 * 0.35
                t = max(0.0, min(1.0, d))
                # Light blue (low error) -> dark slate (high error)
                red = int(59 + (241 - 59) * t)
                grn = int(130 + (245 - 130) * t)
                blu = int(246 + (249 - 246) * t)
                out.append(f'  <rect x="{ox + c * cw}" y="{oy + r * ch}" width="{cw}" height="{ch}" fill="rgb({red},{grn},{blu})" stroke="#ffffff" stroke-width="0.6"/>\n')
        out.append(f'  <rect x="{ox}" y="{oy}" width="{cols * cw}" height="{rows * ch}" fill="none" stroke="#475569" stroke-width="1"/>\n')
        out.append(f'  <text x="{ox + cols * cw / 2:.1f}" y="{oy + rows * ch + 15}" text-anchor="middle" font-size="9.5" fill="#444444">Learning rate (log scale)</text>\n')
        out.append(f'  <text transform="translate({ox - 12},{oy + rows * ch / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="9.5" fill="#444444">Decay coeff.</text>\n')

    out.append(f'  <text x="{w / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="10" fill="#64748b">Darker blue = lower test error (schematic illustration of separability)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def warmup_gpt2_svg() -> str:
    """Qualitative 2x2 schematic of Kosson et al. (2024) Fig. 1."""
    w, h = 480, 270
    out = [_svg_open(w, h, "Qualitative four-panel schematic of GPT-2 warmup schedules, loss, and initial update spike")]
    out.append(f'  <text x="{w / 2:.1f}" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Qualitative schematic: effect of warmup on GPT-2 (AdamW)</text>\n')

    panels = [
        (46, 36, 180, 86, "1. Learning-rate schedule"),
        (274, 36, 180, 86, "2. Val loss vs. peak LR"),
        (46, 154, 180, 86, "3. Training loss"),
        (274, 154, 180, 86, "4. Relative update norm"),
    ]
    for x, y, pw, ph, title in panels:
        out.append(f'  <text x="{x + pw / 2:.1f}" y="{y - 5}" text-anchor="middle" font-size="10" font-weight="600">{title}</text>\n')
        out.append(f'  <line x1="{x}" y1="{y}" x2="{x}" y2="{y + ph}" stroke="#444444" stroke-width="1"/>\n')
        out.append(f'  <line x1="{x}" y1="{y + ph}" x2="{x + pw}" y2="{y + ph}" stroke="#444444" stroke-width="1"/>\n')

    # Panel 1: schedules (no warmup vs linear warmup)
    x, y, pw, ph = panels[0][:4]
    out.append(f'  <polyline fill="none" stroke="#1a1a1a" stroke-width="2" points="{x},{y + ph} {x},{y + 14} {x + pw},{y + ph - 8}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{x},{y + ph} {x + 36},{y + 14} {x + pw},{y + ph - 8}"/>\n')

    # Panel 2: val loss U-curves
    x, y, pw, ph = panels[1][:4]
    p_no = " ".join(f"{x + pw * i / 40:.1f},{y + ph - 20 - 52 * ((i / 40 - 0.35) ** 2 * 3.0):.1f}" for i in range(41))
    p_wu = " ".join(f"{x + pw * i / 40:.1f},{y + ph - 8 - 46 * ((i / 40 - 0.55) ** 2 * 2.5):.1f}" for i in range(41))
    out.append(f'  <polyline fill="none" stroke="#1a1a1a" stroke-width="2" points="{p_no}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{p_wu}"/>\n')

    # Panel 3: training loss
    x, y, pw, ph = panels[2][:4]
    p_tno = " ".join(f"{x + pw * i / 40:.1f},{y + 12 + 52 * (1 - math.exp(-i / 10)):.1f}" for i in range(41))
    p_twu = " ".join(f"{x + pw * i / 40:.1f},{y + 14 + 62 * (1 - math.exp(-i / 12)):.1f}" for i in range(41))
    out.append(f'  <polyline fill="none" stroke="#1a1a1a" stroke-width="2" points="{p_tno}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{p_twu}"/>\n')

    # Panel 4: relative update norm (large spike without warmup)
    x, y, pw, ph = panels[3][:4]
    p_uno = f"{x},{y + 8} {x + 8},{y + 12} {x + 18},{y + ph - 28} {x + pw},{y + ph - 22}"
    p_uwu = f"{x},{y + ph - 6} {x + 28},{y + ph - 44} {x + 56},{y + ph - 32} {x + pw},{y + ph - 22}"
    out.append(f'  <polyline fill="none" stroke="#1a1a1a" stroke-width="2" points="{p_uno}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{p_uwu}"/>\n')

    out.append(f'  <text x="{w / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="10" fill="#64748b">Black: no warmup · Blue: with warmup (qualitative schematic, not digitized data)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def rare_classes_svg() -> str:
    """Qualitative schematic comparing SGD+momentum vs Adam across token frequency deciles."""
    w, h = 480, 230
    out = [_svg_open(w, h, "Qualitative schematic of training loss by token frequency under SGD with momentum and Adam")]
    out.append(f'  <text x="{w / 2:.1f}" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Qualitative schematic: training loss by token frequency</text>\n')

    colors = ["#440154", "#3b528b", "#21918c", "#5ec962", "#d4b415"]
    labels = ["most freq.", "", "", "", "rarest 10%"]

    for idx, (ox, title, is_adam) in enumerate([(48, "SGD with momentum", False), (268, "Adam", True)]):
        oy, pw, ph = 42, 180, 140
        out.append(f'  <text x="{ox + pw / 2:.1f}" y="34" text-anchor="middle" font-size="10.5" font-weight="600">{title}</text>\n')
        out.append(f'  <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy + ph}" stroke="#444444" stroke-width="1.1"/>\n')
        out.append(f'  <line x1="{ox}" y1="{oy + ph}" x2="{ox + pw}" y2="{oy + ph}" stroke="#444444" stroke-width="1.1"/>\n')
        for g, col in enumerate(colors):
            rate = (0.14 + 0.03 * g) if is_adam else max(0.01, 0.24 - 0.056 * g)
            pts = []
            for i in range(41):
                t = i
                y_norm = 0.08 + 0.84 * math.exp(-rate * t * 0.45)
                if not is_adam and g == 4:
                    y_norm = 0.88 - 0.04 * (1 - math.exp(-0.08 * t))
                pts.append(f"{ox + pw * i / 40:.1f},{oy + (1.0 - y_norm) * ph:.1f}")
            out.append(f'  <polyline fill="none" stroke="{col}" stroke-width="2.1" points="{" ".join(pts)}"/>\n')
        out.append(f'  <text x="{ox + pw / 2:.1f}" y="{oy + ph + 16}" text-anchor="middle" font-size="9.5" fill="#444444">Training steps</text>\n')

    out.append(f'  <text x="{w / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="10" fill="#64748b">Dark purple: most frequent · Yellow: rarest tenth (schematic illustration)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def adaptive_generalisation_svg() -> str:
    """Exact reported CIFAR-10 final test errors from Wilson et al. (2017) in adam.mdx."""
    w, h = 460, 230
    ml, mr, mt, mb = 110, 48, 34, 38
    pw, ph = w - ml - mr, h - mt - mb

    data = [
        ("SGD", 7.65, "#2563b0"),
        ("Heavy ball", 7.74, "#0f766e"),
        ("RMSProp", 9.60, "#d97706"),
        ("Adam", 9.78, "#c2410c"),
        ("AdaGrad", 11.34, "#7c2d12"),
    ]
    x_max = 13.0

    def sx(val: float) -> float:
        return ml + (val / x_max) * pw

    out = [_svg_open(w, h, "Reported CIFAR-10 final test error comparing SGD, heavy ball, RMSProp, Adam, and AdaGrad")]
    out.append(f'  <text x="{w / 2:.1f}" y="20" text-anchor="middle" font-size="11.5" font-weight="600">CIFAR-10 final test error (Wilson et al., 2017)</text>\n')

    for xv in (0, 2, 4, 6, 8, 10, 12):
        x = sx(xv)
        stroke = "#444444" if xv == 0 else "#e5e9f0"
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 15}" text-anchor="middle" font-size="10" fill="#444444">{xv}%</text>\n')

    bar_h = 20
    gap = (ph - bar_h * len(data)) / (len(data) + 1)
    for i, (name, val, col) in enumerate(data):
        by = mt + gap + i * (bar_h + gap)
        bw = sx(val) - ml
        out.append(f'  <text x="{ml - 10}" y="{by + bar_h / 2 + 4:.1f}" text-anchor="end" font-size="11" font-weight="600">{name}</text>\n')
        out.append(f'  <rect x="{ml}" y="{by:.1f}" width="{bw:.1f}" height="{bar_h}" rx="2" fill="{col}"/>\n')
        out.append(f'  <text x="{ml + bw + 6:.1f}" y="{by + bar_h / 2 + 4:.1f}" font-size="10.5" font-weight="600" fill="{col}">{val:.2f}%</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 8}" text-anchor="middle" font-size="11">Test error (%)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def tuning_ranking_svg() -> str:
    """Qualitative schematic of Choi et al. (2019): tuning gap closes as more hyperparameters are tuned."""
    w, h = 460, 220
    ml, mr, mt, mb = 56, 22, 34, 46
    pw, ph = w - ml - mr, h - mt - mb

    out = [_svg_open(w, h, "Qualitative schematic showing test error rankings converge when more hyperparameters are tuned")]
    out.append(f'  <text x="{w / 2:.1f}" y="19" text-anchor="middle" font-size="11.5" font-weight="600">Qualitative schematic: tuning budget closes the gap</text>\n')

    # Axes
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    xs = [ml + 0.18 * pw, ml + 0.52 * pw, ml + 0.85 * pw]
    x_labels = ["LR only", "LR + momentum / β₁", "LR + β₁, β₂, ε, schedule"]
    for x, lbl in zip(xs, x_labels):
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" font-size="9.5" fill="#444444">{lbl}</text>\n')

    # Higher y = worse error (top of plot)
    series = [
        ("SGD / Momentum", [0.68, 0.72, 0.74], "#2563b0"),
        ("RMSProp", [0.30, 0.62, 0.73], "#d97706"),
        ("Adam", [0.26, 0.64, 0.75], "#c2410c"),
    ]
    for name, ys, col in series:
        pts = " ".join(f"{x:.1f},{mt + (1.0 - y) * ph:.1f}" for x, y in zip(xs, ys))
        out.append(f'  <polyline fill="none" stroke="{col}" stroke-width="2.3" points="{pts}"/>\n')
        for x, y in zip(xs, ys):
            out.append(f'  <circle cx="{x:.1f}" cy="{mt + (1.0 - y) * ph:.1f}" r="3.8" fill="{col}"/>\n')

    # Legend
    lx, ly = w - mr - 134, mt + 6
    out.append(f'  <rect x="{lx}" y="{ly}" width="128" height="58" rx="3" fill="#ffffff" stroke="#d9dee5"/>\n')
    for i, (name, _, col) in enumerate(series):
        yy = ly + 15 + i * 16
        out.append(f'  <line x1="{lx + 8}" y1="{yy}" x2="{lx + 26}" y2="{yy}" stroke="{col}" stroke-width="2.3"/>\n')
        out.append(f'  <text x="{lx + 32}" y="{yy + 3.5}" font-size="9.5" font-weight="600" fill="{col}">{name}</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11">Hyperparameters tuned (illustrative progression)</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11">Relative accuracy (higher = better)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def main() -> None:
    targets = {
        "sgd/sg-vs-lbfgs.svg": sg_vs_lbfgs_svg,
        "sgd/halving-steps.svg": halving_steps_svg,
        "sgd/error-vs-batch.svg": error_vs_batch_svg,
        "sgd/optimal-rate-vs-batch.svg": optimal_rate_vs_batch_svg,
        "sgd/heavy-ball-cycle.svg": heavy_ball_cycle_svg,
        "adam/adam-vs-amsgrad.svg": adam_vs_amsgrad_svg,
        "adam/decay-grid.svg": decay_grid_svg,
        "adam/warmup-gpt2.svg": warmup_gpt2_svg,
        "adam/rare-classes.svg": rare_classes_svg,
        "adam/adaptive-generalisation.svg": adaptive_generalisation_svg,
        "adam/tuning-ranking.svg": tuning_ranking_svg,
    }
    for rel, fn in targets.items():
        _write(rel, fn())
        print(f"wrote public/figures/{rel}")


if __name__ == "__main__":
    main()
