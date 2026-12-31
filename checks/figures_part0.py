#!/usr/bin/env python3
"""Generate original SVG plots for Part 0 figure replacements (issue #5).

Each function writes a clean, self-contained SVG using CSS-friendly styling
that renders crisply at 390 px and 1440 px in both light and dark modes.
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "public" / "figures"

# Use light-background card inside SVG for reliable legibility in both light and
# dark page themes, matching the pilot replacement style in commit 134b725.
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


def binary_entropy_svg() -> str:
    w, h = 420, 260
    ml, mr, mt, mb = 52, 22, 24, 42
    pw, ph = w - ml - mr, h - mt - mb

    def sx(p: float) -> float:
        return ml + p * pw

    def sy(val: float) -> float:
        return mt + (1.0 - val) * ph

    pts = []
    n = 200
    for i in range(n + 1):
        p = i / n
        if p == 0.0 or p == 1.0:
            val = 0.0
        else:
            val = -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)
        pts.append(f"{sx(p):.2f},{sy(val):.2f}")

    out = [_svg_open(w, h, "Binary entropy curve H(p)")]
    # Grid lines
    for yv in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = sy(yv)
        stroke = "#d9dee5" if yv > 0 else "#444444"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">{yv:g}</text>\n')
    for xv in (0.0, 0.25, 0.5, 0.75, 1.0):
        x = sx(xv)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#444444">{xv:g}</text>\n')

    # Axes
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    # Peak guide at p = 0.5
    out.append(
        f'  <line x1="{sx(0.5):.1f}" y1="{sy(1.0):.1f}" x2="{sx(0.5):.1f}" y2="{sy(0.0):.1f}" '
        'stroke="#2563b0" stroke-width="1" stroke-dasharray="4 3" opacity="0.7"/>\n'
    )

    # Curve
    out.append(
        f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" stroke-linejoin="round" points="{" ".join(pts)}"/>\n'
    )

    # Peak dot and label
    out.append(f'  <circle cx="{sx(0.5):.1f}" cy="{sy(1.0):.1f}" r="3.5" fill="#2563b0"/>\n')
    out.append(
        f'  <text x="{sx(0.5) + 8:.1f}" y="{sy(1.0) + 14:.1f}" fill="#2563b0" font-weight="600">max = 1 bit at p = 0.5</text>\n'
    )

    # Axis labels
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="12">Probability p</text>\n')
    out.append(
        f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="12">H(p) (bits)</text>\n'
    )
    out.append("</svg>\n")
    return "".join(out)


def jensen_svg() -> str:
    w, h = 420, 260
    ml, mr, mt, mb = 52, 24, 24, 42
    pw, ph = w - ml - mr, h - mt - mb

    x_min, x_max = 0.5, 3.5
    y_min, y_max = 0.6, 3.4

    def sx(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - (y - y_min) / (y_max - y_min)) * ph

    def g(x: float) -> float:
        return (x - 2.0) ** 2 + 1.0

    pts = [f"{sx(x):.2f},{sy(g(x)):.2f}" for x in [x_min + i * (x_max - x_min) / 120 for i in range(121)]]

    out = [_svg_open(w, h, "Jensen inequality for a convex parabola")]
    # Grid & axes
    for yv in (1, 2, 3):
        y = sy(yv)
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#d9dee5" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">{yv}</text>\n')
    for xv in (1, 2, 3):
        x = sx(xv)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#444444">{xv}</text>\n')

    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    # Parabola
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" points="{" ".join(pts)}"/>\n')
    out.append(f'  <text x="{sx(3.25):.1f}" y="{sy(g(3.25)) - 6:.1f}" fill="#2563b0" font-weight="600">g(x)</text>\n')

    # Chord between (1, 2) and (3, 2)
    out.append(
        f'  <line x1="{sx(1):.1f}" y1="{sy(2):.1f}" x2="{sx(3):.1f}" y2="{sy(2):.1f}" '
        'stroke="#c2571a" stroke-width="2" stroke-dasharray="5 3"/>\n'
    )
    # Vertical gap at x = 2
    out.append(
        f'  <line x1="{sx(2):.1f}" y1="{sy(1):.1f}" x2="{sx(2):.1f}" y2="{sy(2):.1f}" '
        'stroke="#444444" stroke-width="1.2" stroke-dasharray="3 3"/>\n'
    )

    # Points
    for px, py, color in [(1, 2, "#c2571a"), (3, 2, "#c2571a"), (2, 2, "#c2571a"), (2, 1, "#2563b0")]:
        out.append(f'  <circle cx="{sx(px):.1f}" cy="{sy(py):.1f}" r="4" fill="{color}"/>\n')

    out.append(f'  <text x="{sx(2):.1f}" y="{sy(2) - 10:.1f}" text-anchor="middle" fill="#c2571a" font-weight="600">E[g(X)] = 2</text>\n')
    out.append(f'  <text x="{sx(2):.1f}" y="{sy(1) + 18:.1f}" text-anchor="middle" fill="#2563b0" font-weight="600">g(E[X]) = 1</text>\n')
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="12">x</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="12">g(x)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def inverse_cdf_svg() -> str:
    w, h = 420, 260
    ml, mr, mt, mb = 52, 24, 24, 42
    pw, ph = w - ml - mr, h - mt - mb

    x_min, x_max = 0.0, 4.0

    def sx(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - y) * ph

    out = [_svg_open(w, h, "Inverse CDF sampling on a discrete distribution")]
    out.append(
        '  <defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M0 1 L10 5 L0 9 z" fill="#c2571a"/></marker></defs>\n'
    )
    # Grid
    for yv in (0.0, 0.5, 0.61, 0.8, 1.0):
        y = sy(yv)
        stroke = "#eef1f5" if yv not in (0.0, 0.61) else ("#444444" if yv == 0.0 else "#f6d6c4")
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        col = "#c2571a" if yv == 0.61 else "#444444"
        fw = "600" if yv == 0.61 else "400"
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="{col}" font-weight="{fw}">{yv:g}</text>\n')
    for xv in (1, 2, 3):
        x = sx(xv)
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#444444">{xv}</text>\n')

    # Axes
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    # Step CDF: law (0.5, 0.3, 0.2) -> jumps at 1 (0 -> 0.5), 2 (0.5 -> 0.8), 3 (0.8 -> 1.0)
    steps = [
        (0.0, 0.0, 1.0, 0.0),
        (1.0, 0.5, 2.0, 0.5),
        (2.0, 0.8, 3.0, 0.8),
        (3.0, 1.0, 3.9, 1.0),
    ]
    for x0, y0, x1, y1 in steps:
        out.append(
            f'  <line x1="{sx(x0):.1f}" y1="{sy(y0):.1f}" x2="{sx(x1):.1f}" y2="{sy(y1):.1f}" '
            'stroke="#2563b0" stroke-width="2.4"/>\n'
        )
    for xj, y_lo, y_hi in [(1.0, 0.0, 0.5), (2.0, 0.5, 0.8), (3.0, 0.8, 1.0)]:
        out.append(
            f'  <line x1="{sx(xj):.1f}" y1="{sy(y_lo):.1f}" x2="{sx(xj):.1f}" y2="{sy(y_hi):.1f}" '
            'stroke="#2563b0" stroke-width="1.2" stroke-dasharray="3 3"/>\n'
        )
        out.append(f'  <circle cx="{sx(xj):.1f}" cy="{sy(y_lo):.1f}" r="3.2" fill="#ffffff" stroke="#2563b0" stroke-width="1.6"/>\n')
        out.append(f'  <circle cx="{sx(xj):.1f}" cy="{sy(y_hi):.1f}" r="3.2" fill="#2563b0"/>\n')

    # Arrow from u = 0.61 to jump at x = 2 and down to x-axis
    out.append(
        f'  <line x1="{sx(0.0):.1f}" y1="{sy(0.61):.1f}" x2="{sx(1.96):.1f}" y2="{sy(0.61):.1f}" '
        'stroke="#c2571a" stroke-width="2" marker-end="url(#arr)"/>\n'
    )
    out.append(
        f'  <line x1="{sx(2.0):.1f}" y1="{sy(0.61):.1f}" x2="{sx(2.0):.1f}" y2="{sy(0.02):.1f}" '
        'stroke="#c2571a" stroke-width="2" marker-end="url(#arr)"/>\n'
    )
    out.append(f'  <text x="{sx(0.95):.1f}" y="{sy(0.61) - 7:.1f}" text-anchor="middle" fill="#c2571a" font-weight="600">u = 0.61</text>\n')
    out.append(f'  <text x="{sx(2.08):.1f}" y="{sy(0.15):.1f}" fill="#c2571a" font-weight="600">sample = 2</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="12">x</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="12">F(x)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def relu_pushforward_svg() -> str:
    w, h = 640, 210
    panel_w = 170
    gap = 40
    mt, mb = 30, 38
    ph = h - mt - mb

    out = [_svg_open(w, h, "ReLU pushforward of Uniform(-1, 1)")]

    # Panel 1: y = max(0, x) on [-1, 1]
    ml1 = 42
    def sx1(x: float) -> float: return ml1 + (x + 1.0) / 2.0 * panel_w
    def sy1(y: float) -> float: return mt + (1.0 - y) * ph
    out.append(f'  <text x="{ml1 + panel_w / 2:.1f}" y="18" text-anchor="middle" font-weight="600">1. Map y = max(0, x)</text>\n')
    out.append(f'  <line x1="{ml1}" y1="{mt}" x2="{ml1}" y2="{h - mb}" stroke="#444444" stroke-width="1"/>\n')
    out.append(f'  <line x1="{ml1}" y1="{h - mb}" x2="{ml1 + panel_w}" y2="{h - mb}" stroke="#444444" stroke-width="1"/>\n')
    out.append(
        f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" '
        f'points="{sx1(-1):.1f},{sy1(0):.1f} {sx1(0):.1f},{sy1(0):.1f} {sx1(1):.1f},{sy1(1):.1f}"/>\n'
    )
    for xv in (-1, 0, 1):
        out.append(f'  <text x="{sx1(xv):.1f}" y="{h - mb + 14}" text-anchor="middle" fill="#444444">{xv}</text>\n')
    out.append(f'  <text x="{ml1 - 6}" y="{sy1(1) + 4:.1f}" text-anchor="end" fill="#444444">1</text>\n')
    out.append(f'  <text x="{ml1 - 6}" y="{sy1(0) + 4:.1f}" text-anchor="end" fill="#444444">0</text>\n')
    out.append(f'  <text x="{ml1 + panel_w / 2:.1f}" y="{h - 8}" text-anchor="middle" fill="#444444">x ~ Uniform[-1, 1]</text>\n')

    # Panel 2: Output CDF F_Y(y)
    ml2 = ml1 + panel_w + gap
    def sx2(y: float) -> float: return ml2 + (y + 0.5) / 1.8 * panel_w
    def sy2(f: float) -> float: return mt + (1.0 - f) * ph
    out.append(f'  <text x="{ml2 + panel_w / 2:.1f}" y="18" text-anchor="middle" font-weight="600">2. Output CDF F(y)</text>\n')
    out.append(f'  <line x1="{ml2}" y1="{mt}" x2="{ml2}" y2="{h - mb}" stroke="#444444" stroke-width="1"/>\n')
    out.append(f'  <line x1="{ml2}" y1="{h - mb}" x2="{ml2 + panel_w}" y2="{h - mb}" stroke="#444444" stroke-width="1"/>\n')
    out.append(f'  <line x1="{sx2(-0.5):.1f}" y1="{sy2(0):.1f}" x2="{sx2(0):.1f}" y2="{sy2(0):.1f}" stroke="#2563b0" stroke-width="2.4"/>\n')
    out.append(f'  <line x1="{sx2(0):.1f}" y1="{sy2(0):.1f}" x2="{sx2(0):.1f}" y2="{sy2(0.5):.1f}" stroke="#2563b0" stroke-width="1.2" stroke-dasharray="3 3"/>\n')
    out.append(
        f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" '
        f'points="{sx2(0):.1f},{sy2(0.5):.1f} {sx2(1):.1f},{sy2(1):.1f} {sx2(1.3):.1f},{sy2(1):.1f}"/>\n'
    )
    out.append(f'  <circle cx="{sx2(0):.1f}" cy="{sy2(0.5):.1f}" r="3.2" fill="#2563b0"/>\n')
    out.append(f'  <circle cx="{sx2(0):.1f}" cy="{sy2(0):.1f}" r="3.2" fill="#ffffff" stroke="#2563b0" stroke-width="1.6"/>\n')
    out.append(f'  <text x="{ml2 - 6}" y="{sy2(1) + 4:.1f}" text-anchor="end" fill="#444444">1</text>\n')
    out.append(f'  <text x="{ml2 - 6}" y="{sy2(0.5) + 4:.1f}" text-anchor="end" fill="#444444">½</text>\n')
    out.append(f'  <text x="{ml2 - 6}" y="{sy2(0) + 4:.1f}" text-anchor="end" fill="#444444">0</text>\n')
    for yv in (0, 1):
        out.append(f'  <text x="{sx2(yv):.1f}" y="{h - mb + 14}" text-anchor="middle" fill="#444444">{yv}</text>\n')
    out.append(f'  <text x="{ml2 + panel_w / 2:.1f}" y="{h - 8}" text-anchor="middle" fill="#444444">y</text>\n')

    # Panel 3: Output law (point mass stem + dashed density)
    ml3 = ml2 + panel_w + gap
    def sx3(y: float) -> float: return ml3 + (y + 0.5) / 1.8 * panel_w
    def sy3(v: float) -> float: return mt + (1.0 - v / 0.8) * ph
    out.append(f'  <text x="{ml3 + panel_w / 2:.1f}" y="18" text-anchor="middle" font-weight="600">3. Output law (mass + density)</text>\n')
    out.append(f'  <line x1="{ml3}" y1="{mt}" x2="{ml3}" y2="{h - mb}" stroke="#444444" stroke-width="1"/>\n')
    out.append(f'  <line x1="{ml3}" y1="{h - mb}" x2="{ml3 + panel_w}" y2="{h - mb}" stroke="#444444" stroke-width="1"/>\n')
    # Point mass stem at y=0
    out.append(f'  <line x1="{sx3(0):.1f}" y1="{sy3(0):.1f}" x2="{sx3(0):.1f}" y2="{sy3(0.5):.1f}" stroke="#c2571a" stroke-width="2.6"/>\n')
    out.append(f'  <circle cx="{sx3(0):.1f}" cy="{sy3(0.5):.1f}" r="4" fill="#c2571a"/>\n')
    out.append(f'  <text x="{sx3(0) - 6:.1f}" y="{sy3(0.5) - 6:.1f}" text-anchor="end" fill="#c2571a" font-size="10">mass ½</text>\n')
    # Density dashed line on (0, 1]
    out.append(f'  <line x1="{sx3(0):.1f}" y1="{sy3(0.5):.1f}" x2="{sx3(1):.1f}" y2="{sy3(0.5):.1f}" stroke="#2563b0" stroke-width="2.2" stroke-dasharray="5 3"/>\n')
    out.append(f'  <text x="{sx3(0.5):.1f}" y="{sy3(0.5) - 6:.1f}" text-anchor="middle" fill="#2563b0" font-size="10">density ½</text>\n')
    for yv in (0, 1):
        out.append(f'  <text x="{sx3(yv):.1f}" y="{h - mb + 14}" text-anchor="middle" fill="#444444">{yv}</text>\n')
    out.append(f'  <text x="{ml3 - 6}" y="{sy3(0.5) + 4:.1f}" text-anchor="end" fill="#444444">½</text>\n')
    out.append(f'  <text x="{ml3 - 6}" y="{sy3(0) + 4:.1f}" text-anchor="end" fill="#444444">0</text>\n')
    out.append(f'  <text x="{ml3 + panel_w / 2:.1f}" y="{h - 8}" text-anchor="middle" fill="#444444">y</text>\n')

    out.append("</svg>\n")
    return "".join(out)


def finite_difference_svg() -> str:
    """Real IEEE-754 float64 forward and central difference error for f(x)=sin(x) at x=1."""
    w, h = 460, 280
    ml, mr, mt, mb = 60, 22, 24, 44
    pw, ph = w - ml - mr, h - mt - mb

    log_h_min, log_h_max = -15.0, 0.0
    log_e_min, log_e_max = -12.0, 0.5

    def sx(lh: float) -> float:
        return ml + (lh - log_h_min) / (log_h_max - log_h_min) * pw

    def sy(le: float) -> float:
        clamped = max(log_e_min, min(log_e_max, le))
        return mt + (1.0 - (clamped - log_e_min) / (log_e_max - log_e_min)) * ph

    x0 = 1.0
    exact = math.cos(x0)
    fwd_segs: list[list[str]] = [[]]
    cen_segs: list[list[str]] = [[]]
    steps = 120
    for i in range(steps + 1):
        lh = log_h_min + (log_h_max - log_h_min) * i / steps
        step = 10.0 ** lh
        err_f = abs((math.sin(x0 + step) - math.sin(x0)) / step - exact)
        err_c = abs((math.sin(x0 + step) - math.sin(x0 - step)) / (2.0 * step) - exact)
        if err_f > 0 and math.log10(err_f) >= log_e_min:
            fwd_segs[-1].append(f"{sx(lh):.2f},{sy(math.log10(err_f)):.2f}")
        elif fwd_segs[-1]:
            fwd_segs.append([])
        if err_c > 0 and math.log10(err_c) >= log_e_min:
            cen_segs[-1].append(f"{sx(lh):.2f},{sy(math.log10(err_c)):.2f}")
        elif cen_segs[-1]:
            cen_segs.append([])

    out = [_svg_open(w, h, "Log-log plot of forward and central finite difference error")]
    for lh in (-15, -12, -9, -6, -3, 0):
        x = sx(lh)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#444444">1e{lh}</text>\n')
    for le in (-12, -9, -6, -3, 0):
        y = sy(le)
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#d9dee5" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">1e{le}</text>\n')

    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    for seg in fwd_segs:
        if len(seg) > 1:
            out.append(f'  <polyline fill="none" stroke="#1a1a1a" stroke-width="1.8" points="{" ".join(seg)}"/>\n')
    for seg in cen_segs:
        if len(seg) > 1:
            out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="1.9" stroke-dasharray="5 3" points="{" ".join(seg)}"/>\n')

    # Legend
    lx, ly = ml + 14, mt + 14
    out.append(f'  <rect x="{lx - 6}" y="{ly - 10}" width="136" height="38" rx="3" fill="#ffffff" stroke="#d9dee5"/>\n')
    out.append(f'  <line x1="{lx}" y1="{ly + 2}" x2="{lx + 24}" y2="{ly + 2}" stroke="#1a1a1a" stroke-width="1.8"/>\n')
    out.append(f'  <text x="{lx + 30}" y="{ly + 6}">forward (solid)</text>\n')
    out.append(f'  <line x1="{lx}" y1="{ly + 19}" x2="{lx + 24}" y2="{ly + 19}" stroke="#2563b0" stroke-width="1.9" stroke-dasharray="5 3"/>\n')
    out.append(f'  <text x="{lx + 30}" y="{ly + 23}" fill="#2563b0">central (dashed)</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="12">Step size h</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="12">Absolute error</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def shannon_grouping_svg() -> str:
    w, h = 480, 220
    out = [_svg_open(w, h, "Two trees showing Shannon grouping property for probabilities 1/2, 1/3, and 1/6")]

    # Left tree: single 3-way split
    lx0, ly0 = 110, 46
    out.append(f'  <text x="{lx0}" y="24" text-anchor="middle" font-size="12" font-weight="600">One-step choice</text>\n')
    leaves_l = [(44, 152, "1/2"), (110, 152, "1/3"), (176, 152, "1/6")]
    for lx, ly, lbl in leaves_l:
        out.append(f'  <line x1="{lx0}" y1="{ly0}" x2="{lx}" y2="{ly}" stroke="#444444" stroke-width="1.6"/>\n')
        out.append(f'  <circle cx="{lx}" cy="{ly}" r="4.5" fill="#2563b0"/>\n')
        out.append(f'  <text x="{lx}" y="{ly + 20}" text-anchor="middle" font-weight="600" fill="#2563b0">{lbl}</text>\n')
    out.append(f'  <circle cx="{lx0}" cy="{ly0}" r="5" fill="#1a1a1a"/>\n')
    out.append(f'  <text x="{lx0}" y="198" text-anchor="middle" fill="#444444">H(1/2, 1/3, 1/6) ≈ 1.459 bits</text>\n')

    # Equals sign
    out.append('  <text x="234" y="108" text-anchor="middle" font-size="22" fill="#444444">=</text>\n')

    # Right tree: two-step split
    rx0, ry0 = 345, 42
    mid_l = (290, 108)
    mid_r = (400, 108)
    out.append(f'  <text x="{rx0}" y="24" text-anchor="middle" font-size="12" font-weight="600">Two-step choice</text>\n')
    out.append(f'  <line x1="{rx0}" y1="{ry0}" x2="{mid_l[0]}" y2="{mid_l[1]}" stroke="#444444" stroke-width="1.6"/>\n')
    out.append(f'  <line x1="{rx0}" y1="{ry0}" x2="{mid_r[0]}" y2="{mid_r[1]}" stroke="#444444" stroke-width="1.6"/>\n')
    out.append(f'  <text x="303" y="72" text-anchor="end" fill="#444444">1/2</text>\n')
    out.append(f'  <text x="387" y="72" text-anchor="start" fill="#444444">1/2</text>\n')
    # Second split under right node
    r_l = (362, 158)
    r_r = (438, 158)
    out.append(f'  <line x1="{mid_r[0]}" y1="{mid_r[1]}" x2="{r_l[0]}" y2="{r_l[1]}" stroke="#2563b0" stroke-width="1.6"/>\n')
    out.append(f'  <line x1="{mid_r[0]}" y1="{mid_r[1]}" x2="{r_r[0]}" y2="{r_r[1]}" stroke="#2563b0" stroke-width="1.6"/>\n')
    out.append(f'  <text x="372" y="136" text-anchor="end" fill="#2563b0">2/3</text>\n')
    out.append(f'  <text x="428" y="136" text-anchor="start" fill="#2563b0">1/3</text>\n')

    out.append(f'  <circle cx="{rx0}" cy="{ry0}" r="5" fill="#1a1a1a"/>\n')
    out.append(f'  <circle cx="{mid_l[0]}" cy="{mid_l[1]}" r="4.5" fill="#2563b0"/>\n')
    out.append(f'  <text x="{mid_l[0]}" y="{mid_l[1] + 20}" text-anchor="middle" font-weight="600" fill="#2563b0">1/2</text>\n')
    out.append(f'  <circle cx="{mid_r[0]}" cy="{mid_r[1]}" r="4.5" fill="#1a1a1a"/>\n')
    out.append(f'  <circle cx="{r_l[0]}" cy="{r_l[1]}" r="4.5" fill="#2563b0"/>\n')
    out.append(f'  <text x="{r_l[0]}" y="{r_l[1] + 18}" text-anchor="middle" font-weight="600" fill="#2563b0">1/3</text>\n')
    out.append(f'  <circle cx="{r_r[0]}" cy="{r_r[1]}" r="4.5" fill="#2563b0"/>\n')
    out.append(f'  <text x="{r_r[0]}" y="{r_r[1] + 18}" text-anchor="middle" font-weight="600" fill="#2563b0">1/6</text>\n')

    out.append(f'  <text x="{rx0}" y="198" text-anchor="middle" fill="#444444">H(1/2, 1/2) + (1/2) H(2/3, 1/3) ≈ 1.459 bits</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def expectation_grouping_svg() -> str:
    w, h = 480, 220
    out = [_svg_open(w, h, "Nine outcomes labelled 0, 1, or 2 grouped into three boxes by value")]

    # Left panel: ungrouped 3x3 outcomes
    out.append('  <text x="108" y="24" text-anchor="middle" font-size="12" font-weight="600">By outcome ω ∈ Ω</text>\n')
    out.append('  <rect x="28" y="38" width="160" height="148" rx="6" fill="#f7f9fc" stroke="#8b95a5" stroke-width="1.2"/>\n')
    # 9 equally likely outcomes with values 0 (two), 1 (four), 2 (three)
    vals_left = [
        (60, 74, 1), (108, 74, 0), (156, 74, 2),
        (60, 112, 2), (108, 112, 1), (156, 112, 0),
        (60, 150, 1), (108, 150, 2), (156, 150, 1),
    ]
    colors = {0: "#475569", 1: "#2563b0", 2: "#0f766e"}
    fills = {0: "#e2e8f0", 1: "#dbeafe", 2: "#ccfbf1"}
    for cx, cy, v in vals_left:
        out.append(f'  <circle cx="{cx}" cy="{cy}" r="14" fill="{fills[v]}" stroke="{colors[v]}" stroke-width="1.5"/>\n')
        out.append(f'  <text x="{cx}" y="{cy + 4}" text-anchor="middle" font-weight="600" fill="{colors[v]}">{v}</text>\n')
    out.append('  <text x="108" y="204" text-anchor="middle" fill="#444444">E[X] = Σ<tspan baseline-shift="sub" font-size="8">ω</tspan> X(ω) P({ω})</text>\n')

    # Arrow between panels
    out.append('  <line x1="202" y1="112" x2="238" y2="112" stroke="#444444" stroke-width="1.5"/>\n')
    out.append('  <polygon points="238,107 248,112 238,117" fill="#444444"/>\n')

    # Right panel: grouped by value x
    out.append('  <text x="356" y="24" text-anchor="middle" font-size="12" font-weight="600">Grouped by value x</text>\n')
    groups = [
        (264, 42, 184, 38, 0, 2, "P(X = 0) = 2/9"),
        (264, 92, 184, 38, 1, 4, "P(X = 1) = 4/9"),
        (264, 142, 184, 38, 2, 3, "P(X = 2) = 3/9"),
    ]
    for gx, gy, gw, gh, v, count, plabel in groups:
        out.append(f'  <rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="5" fill="{fills[v]}" stroke="{colors[v]}" stroke-width="1.3"/>\n')
        for i in range(count):
            cx = gx + 18 + i * 24
            cy = gy + gh / 2
            out.append(f'  <circle cx="{cx}" cy="{cy:.1f}" r="9" fill="#ffffff" stroke="{colors[v]}" stroke-width="1.3"/>\n')
            out.append(f'  <text x="{cx}" y="{cy + 3.5:.1f}" text-anchor="middle" font-size="10" font-weight="600" fill="{colors[v]}">{v}</text>\n')
        out.append(f'  <text x="{gx + gw - 10}" y="{gy + 23}" text-anchor="end" font-size="10.5" fill="{colors[v]}" font-weight="600">{plabel}</text>\n')
    out.append('  <text x="356" y="204" text-anchor="middle" fill="#444444">E[X] = Σ x P(X = x) = 10/9</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def linearity_table_svg() -> str:
    w, h = 440, 240
    out = [_svg_open(w, h, "Table of paired draws of X, Y, and X + Y showing that column means add")]
    rows = [(2, 5), (0, 1), (4, 3), (1, 6), (3, 0)]
    xs = [r[0] for r in rows]
    ys = [r[1] for r in rows]
    sums = [x + y for x, y in rows]
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    mean_s = sum(sums) / len(sums)

    tx, ty = 54, 30
    cw = [68, 86, 86, 92]
    rh = 26
    total_w = sum(cw)
    col_x = [tx]
    for width in cw[:-1]:
        col_x.append(col_x[-1] + width)

    headers = ["draw i", "Xᵢ", "Yᵢ", "Xᵢ + Yᵢ"]
    # Header background
    out.append(f'  <rect x="{tx}" y="{ty}" width="{total_w}" height="{rh}" fill="#eef2f7" stroke="#94a3b8" stroke-width="1"/>\n')
    for cx, width, text in zip(col_x, cw, headers):
        out.append(f'  <text x="{cx + width / 2:.1f}" y="{ty + 17}" text-anchor="middle" font-weight="600" fill="#1a1a1a">{text}</text>\n')

    for i, (xv, yv) in enumerate(rows):
        ry = ty + rh * (i + 1)
        bg = "#ffffff" if i % 2 == 0 else "#f8fafc"
        out.append(f'  <rect x="{tx}" y="{ry}" width="{total_w}" height="{rh}" fill="{bg}" stroke="#cbd5e1" stroke-width="0.8"/>\n')
        vals = [str(i + 1), str(xv), str(yv), str(xv + yv)]
        for j, (cx, width, val) in enumerate(zip(col_x, cw, vals)):
            fill = "#2563b0" if j == 3 else "#334155"
            out.append(f'  <text x="{cx + width / 2:.1f}" y="{ry + 17}" text-anchor="middle" fill="{fill}">{val}</text>\n')

    # Mean row
    my = ty + rh * (len(rows) + 1)
    out.append(f'  <rect x="{tx}" y="{my}" width="{total_w}" height="{rh + 2}" fill="#dbeafe" stroke="#2563b0" stroke-width="1.2"/>\n')
    means = ["mean", f"{mean_x:.1f}", f"{mean_y:.1f}", f"{mean_s:.1f}"]
    for cx, width, val in zip(col_x, cw, means):
        out.append(f'  <text x="{cx + width / 2:.1f}" y="{my + 18}" text-anchor="middle" font-weight="700" fill="#1e3a8a">{val}</text>\n')

    # Vertical column dividers
    cur_x = tx
    for width in cw[:-1]:
        cur_x += width
        out.append(f'  <line x1="{cur_x}" y1="{ty}" x2="{cur_x}" y2="{my + rh + 2}" stroke="#cbd5e1" stroke-width="0.8"/>\n')

    out.append(f'  <text x="{w / 2:.1f}" y="226" text-anchor="middle" font-size="11.5" font-weight="600" fill="#1a1a1a">avg(X) + avg(Y) = {mean_x:.1f} + {mean_y:.1f} = {mean_s:.1f} = avg(X + Y)  (illustrative draws)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def square_uniform_svg() -> str:
    w, h = 460, 260
    ml, mr, mt, mb = 50, 24, 24, 42
    pw, ph = w - ml - mr, h - mt - mb
    x_min, x_max = -0.35, 1.35
    y_min, y_max = 0.0, 2.5

    def sx(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - (y - y_min) / (y_max - y_min)) * ph

    out = [_svg_open(w, h, "PDF f(x) = 1/(2 sqrt(x)) and CDF F(x) = sqrt(x) for X = U squared")]
    # Grid
    for yv in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5):
        y = sy(yv)
        stroke = "#d9dee5" if yv > 0 else "#444444"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">{yv:g}</text>\n')
    for xv in (0.0, 0.25, 0.5, 0.75, 1.0):
        x = sx(xv)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#444444">{xv:g}</text>\n')

    # Axes
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    # Thick zero-density segments outside [0, 1]
    y0 = sy(0.0)
    out.append(f'  <line x1="{sx(x_min):.1f}" y1="{y0:.1f}" x2="{sx(0.0):.1f}" y2="{y0:.1f}" stroke="#2563b0" stroke-width="3.6"/>\n')
    out.append(f'  <line x1="{sx(1.0):.1f}" y1="{y0:.1f}" x2="{sx(x_max):.1f}" y2="{y0:.1f}" stroke="#2563b0" stroke-width="3.6"/>\n')

    # PDF curve f(x) = 1 / (2 sqrt(x)) clipped at y_max = 2.5 (x >= 0.04)
    pdf_pts = []
    for i in range(1, 201):
        x = 0.04 + (1.0 - 0.04) * (i / 200)
        y = 1.0 / (2.0 * math.sqrt(x))
        if y <= y_max:
            pdf_pts.append(f"{sx(x):.2f},{sy(y):.2f}")
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.4" points="{" ".join(pdf_pts)}"/>\n')
    out.append(f'  <circle cx="{sx(1.0):.1f}" cy="{sy(0.5):.1f}" r="3.5" fill="#2563b0"/>\n')

    # CDF curve F(x) = sqrt(x) on [0, 1]
    cdf_pts = [f"{sx(i / 200):.2f},{sy(math.sqrt(i / 200)):.2f}" for i in range(201)]
    out.append(f'  <polyline fill="none" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 3" points="{" ".join(cdf_pts)}"/>\n')
    out.append(f'  <line x1="{sx(x_min):.1f}" y1="{sy(0.0):.1f}" x2="{sx(0.0):.1f}" y2="{sy(0.0):.1f}" stroke="#0f766e" stroke-width="1.6" stroke-dasharray="6 3"/>\n')
    out.append(f'  <line x1="{sx(1.0):.1f}" y1="{sy(1.0):.1f}" x2="{sx(x_max):.1f}" y2="{sy(1.0):.1f}" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 3"/>\n')

    # Legend
    lx, ly = sx(0.52), sy(2.22)
    out.append(f'  <rect x="{lx - 8:.1f}" y="{ly - 12:.1f}" width="150" height="38" rx="3" fill="#ffffff" stroke="#d9dee5"/>\n')
    out.append(f'  <line x1="{lx:.1f}" y1="{ly:.1f}" x2="{lx + 22:.1f}" y2="{ly:.1f}" stroke="#2563b0" stroke-width="2.4"/>\n')
    out.append(f'  <text x="{lx + 28:.1f}" y="{ly + 4:.1f}" fill="#2563b0">PDF  1 / (2√x)</text>\n')
    out.append(f'  <line x1="{lx:.1f}" y1="{ly + 17:.1f}" x2="{lx + 22:.1f}" y2="{ly + 17:.1f}" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 3"/>\n')
    out.append(f'  <text x="{lx + 28:.1f}" y="{ly + 21:.1f}" fill="#0f766e">CDF  √x</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="12">x</text>\n')
    out.append(f'  <text transform="translate(16,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="12">density / probability</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def likelihood_heights_svg() -> str:
    w, h = 460, 240
    ml, mr, mt, mb = 44, 24, 24, 42
    pw, ph = w - ml - mr, h - mt - mb
    x_min, x_max = -3.4, 3.4
    mu, sigma = 0.25, 1.05

    def pdf(x: float) -> float:
        return (1.0 / (sigma * math.sqrt(2.0 * math.pi))) * math.exp(-0.5 * ((x - mu) / sigma) ** 2)

    y_max = 0.44

    def sx(x: float) -> float:
        return ml + (x - x_min) / (x_max - x_min) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - y / y_max) * ph

    out = [_svg_open(w, h, "Gaussian density curve with seven data points joined by vertical lines showing likelihood heights")]
    # Horizontal axis
    y0 = sy(0.0)
    out.append(f'  <line x1="{ml}" y1="{y0:.1f}" x2="{w - mr}" y2="{y0:.1f}" stroke="#444444" stroke-width="1.3"/>\n')

    # Vertical lines and points for 7 illustrative data points
    data = [-1.6, -0.9, -0.25, 0.2, 0.75, 1.4, 2.15]
    for xi in data:
        yi = pdf(xi)
        out.append(f'  <line x1="{sx(xi):.1f}" y1="{y0:.1f}" x2="{sx(xi):.1f}" y2="{sy(yi):.1f}" stroke="#2563b0" stroke-width="1.2" stroke-dasharray="3 2"/>\n')

    # Gaussian curve
    pts = [f"{sx(x_min + (x_max - x_min) * i / 220):.2f},{sy(pdf(x_min + (x_max - x_min) * i / 220)):.2f}" for i in range(221)]
    out.append(f'  <polyline fill="none" stroke="#c2410c" stroke-width="2.4" points="{" ".join(pts)}"/>\n')

    # Data dots on axis and density dots on curve
    for xi in data:
        yi = pdf(xi)
        out.append(f'  <circle cx="{sx(xi):.1f}" cy="{y0:.1f}" r="3.2" fill="#1a1a1a"/>\n')
        out.append(f'  <circle cx="{sx(xi):.1f}" cy="{sy(yi):.1f}" r="3.2" fill="#2563b0"/>\n')

    out.append(f'  <text x="{sx(mu + 1.35):.1f}" y="{sy(pdf(mu + 1.15)) - 6:.1f}" fill="#c2410c" font-weight="600">N(x | μ, σ²)</text>\n')
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="12">x  (illustrative data points; product of vertical heights = L(μ, σ²))</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def _die_avg_pmf(n: int) -> tuple[list[float], list[float]]:
    # Exact discrete convolution of n fair 6-sided dice
    counts = [1]
    for _ in range(n):
        nxt = [0] * (len(counts) + 5)
        for i, c in enumerate(counts):
            for face in range(6):
                nxt[i + face] += c
        counts = nxt
    total = 6 ** n
    xs = [(s + n) / n for s in range(len(counts))]
    ps = [c / total for c in counts]
    return xs, ps


def die_averages_svg() -> str:
    w, h = 460, 290
    ml, mr, mt, mb = 50, 22, 22, 34
    pw = w - ml - mr
    ph = 92
    gap = 46

    out = [_svg_open(w, h, "Exact distribution of the average of n fair die rolls for n = 10 and n = 100")]
    panels = [
        (10, mt, 1.0, 6.0, "n = 10   (σ = 0.540)"),
        (100, mt + ph + gap, 2.75, 4.25, "n = 100  (σ = 0.171)"),
    ]
    for n, y_top, x_min, x_max, title in panels:
        xs, ps = _die_avg_pmf(n)
        # Keep only values inside view window
        pairs = [(x, p) for x, p in zip(xs, ps) if x_min <= x <= x_max]
        p_max = max(p for _, p in pairs) * 1.12
        y_base = y_top + ph

        def sx(x: float) -> float:
            return ml + (x - x_min) / (x_max - x_min) * pw

        def sy(p: float) -> float:
            return y_base - (p / p_max) * ph

        out.append(f'  <text x="{ml + 4}" y="{y_top + 12}" font-size="11.5" font-weight="600" fill="#1a1a1a">{title}</text>\n')
        out.append(f'  <line x1="{ml}" y1="{y_base}" x2="{w - mr}" y2="{y_base}" stroke="#444444" stroke-width="1.2"/>\n')

        step_px = pw / max(1, len(pairs))
        bar_w = max(1.2, step_px * 0.85)
        for x, p in pairs:
            bx = sx(x) - bar_w / 2
            by = sy(p)
            out.append(f'  <rect x="{bx:.2f}" y="{by:.2f}" width="{bar_w:.2f}" height="{max(0.0, y_base - by):.2f}" fill="#2563b0" opacity="0.88"/>\n')

        # Mean marker at 3.5
        out.append(f'  <line x1="{sx(3.5):.1f}" y1="{y_top + 16}" x2="{sx(3.5):.1f}" y2="{y_base}" stroke="#c2410c" stroke-width="1.1" stroke-dasharray="3 2"/>\n')

        ticks = [1.0, 2.0, 3.0, 3.5, 4.0, 5.0, 6.0] if n == 10 else [2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.25]
        for tv in ticks:
            tx = sx(tv)
            out.append(f'  <text x="{tx:.1f}" y="{y_base + 14}" text-anchor="middle" font-size="10" fill="#444444">{tv:g}</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 8}" text-anchor="middle" font-size="11.5">Sample mean of n fair die rolls  (exact convolution)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def fisher_equal_information_svg() -> str:
    """Cauchy(0, 1) vs Normal(0, 2): both have Fisher information 1/2 about location."""
    w, h = 440, 260
    ml, mr, mt, mb = 52, 22, 28, 42
    pw, ph = w - ml - mr, h - mt - mb
    xmin, xmax = -5.5, 5.5
    ymax = 0.36

    def sx(x: float) -> float:
        return ml + (x - xmin) / (xmax - xmin) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - y / ymax) * ph

    out = [_svg_open(w, h, "Cauchy(0,1) and Normal(0,2) densities with equal Fisher information 1/2")]

    # Grid
    for yv in (0.0, 0.1, 0.2, 0.3):
        y = sy(yv)
        stroke = "#d9dee5" if yv > 0 else "#444444"
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#444444">{yv:.1f}</text>\n')
    for xv in (-4, -2, 0, 2, 4):
        x = sx(xv)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#eef1f5" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 16}" text-anchor="middle" fill="#444444">{xv}</text>\n')

    # Axes
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#444444" stroke-width="1.2"/>\n')

    n = 220
    cauchy_pts = []
    normal_pts = []
    for i in range(n + 1):
        x = xmin + (xmax - xmin) * i / n
        fc = 1.0 / (math.pi * (1.0 + x * x))
        fn = math.exp(-x * x / 4.0) / math.sqrt(4.0 * math.pi)
        cauchy_pts.append(f"{sx(x):.2f},{sy(fc):.2f}")
        normal_pts.append(f"{sx(x):.2f},{sy(fn):.2f}")

    out.append(
        f'  <polyline fill="none" stroke="#c2410c" stroke-width="2.2" stroke-dasharray="6 3" '
        f'points="{" ".join(normal_pts)}"/>\n'
    )
    out.append(
        f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.3" points="{" ".join(cauchy_pts)}"/>\n'
    )

    # Legend
    lx, ly = w - mr - 146, mt + 8
    out.append(f'  <rect x="{lx}" y="{ly}" width="140" height="44" rx="3" fill="#ffffff" stroke="#d9dee5"/>\n')
    out.append(f'  <line x1="{lx + 10}" y1="{ly + 15}" x2="{lx + 30}" y2="{ly + 15}" stroke="#2563b0" stroke-width="2.3"/>\n')
    out.append(f'  <text x="{lx + 36}" y="{ly + 19}" font-size="10.5">A: Cauchy(0, 1)</text>\n')
    out.append(f'  <line x1="{lx + 10}" y1="{ly + 32}" x2="{lx + 30}" y2="{ly + 32}" stroke="#c2410c" stroke-width="2.2" stroke-dasharray="6 3"/>\n')
    out.append(f'  <text x="{lx + 36}" y="{ly + 36}" font-size="10.5">B: Normal(0, σ² = 2)</text>\n')

    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{mt - 10}" text-anchor="middle" font-size="12" font-weight="600">Equal Fisher information I(θ) = 1/2</text>\n')
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11">x − θ</text>\n')
    out.append(f'  <text x="15" y="{mt + ph / 2:.1f}" text-anchor="middle" font-size="11" transform="rotate(-90 15 {mt + ph / 2:.1f})">Density</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def bishop_mixture_singularity_svg() -> str:
    """Two-Gaussian mixture likelihood singularity as one component collapses onto x_i."""
    w, h = 440, 260
    ml, mr, mt, mb = 44, 20, 28, 42
    pw, ph = w - ml - mr, h - mt - mb
    xmin, xmax = -3.4, 3.8
    ymax = 1.65

    def sx(x: float) -> float:
        return ml + (x - xmin) / (xmax - xmin) * pw

    def sy(y: float) -> float:
        return mt + (1.0 - y / ymax) * ph

    def gauss(x: float, mu: float, sig: float) -> float:
        return math.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * math.sqrt(2.0 * math.pi))

    out = [_svg_open(w, h, "Gaussian mixture with one broad component and one narrow spike on a single data point")]

    # Baseline axis
    out.append(f'  <line x1="{ml}" y1="{sy(0):.1f}" x2="{w - mr}" y2="{sy(0):.1f}" stroke="#444444" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{sy(0):.1f}" stroke="#444444" stroke-width="1.2"/>\n')

    # Broad component: 0.5 * N(0, 1.35^2)
    n = 280
    broad_pts = []
    spike_pts = []
    for i in range(n + 1):
        x = xmin + (xmax - xmin) * i / n
        fb = 0.5 * gauss(x, -0.3, 1.25)
        fs = min(ymax * 0.98, 0.5 * gauss(x, 2.4, 0.11))
        broad_pts.append(f"{sx(x):.2f},{sy(fb):.2f}")
        spike_pts.append(f"{sx(x):.2f},{sy(fs):.2f}")

    # Shaded areas
    out.append(
        f'  <polygon fill="#dbeafe" opacity="0.55" '
        f'points="{sx(xmin):.2f},{sy(0):.2f} {" ".join(broad_pts)} {sx(xmax):.2f},{sy(0):.2f}"/>\n'
    )
    out.append(
        f'  <polyline fill="none" stroke="#2563b0" stroke-width="2.1" points="{" ".join(broad_pts)}"/>\n'
    )
    out.append(
        f'  <polyline fill="none" stroke="#c2410c" stroke-width="2.2" points="{" ".join(spike_pts)}"/>\n'
    )

    # Data points
    pts_x = [-2.0, -1.3, -0.8, -0.4, 0.0, 0.4, 0.9, 1.3, 2.4]
    for xi in pts_x:
        color = "#c2410c" if abs(xi - 2.4) < 1e-6 else "#1a1a1a"
        out.append(f'  <circle cx="{sx(xi):.1f}" cy="{sy(0):.1f}" r="4" fill="{color}"/>\n')

    # Labels
    out.append(f'  <text x="{sx(-0.3):.1f}" y="{sy(0.24):.1f}" text-anchor="middle" font-size="10.5" fill="#2563b0">broad component</text>\n')
    out.append(f'  <text x="{sx(2.4):.1f}" y="{sy(1.48):.1f}" text-anchor="end" dx="-10" font-size="10.5" fill="#c2410c">σ → 0, peak ∝ 1/σ</text>\n')
    out.append(f'  <text x="{sx(2.4):.1f}" y="{sy(0) + 18:.1f}" text-anchor="middle" font-size="10.5" fill="#c2410c">xᵢ</text>\n')
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{mt - 10}" text-anchor="middle" font-size="12" font-weight="600">Mixture likelihood singularity</text>\n')
    out.append(f'  <text x="{ml + pw / 2:.1f}" y="{h - 10}" text-anchor="middle" font-size="11">x</text>\n')
    out.append(f'  <text x="16" y="{mt + ph / 2:.1f}" text-anchor="middle" font-size="11" transform="rotate(-90 16 {mt + ph / 2:.1f})">Density p(x)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def blitzstein_correlation_svg() -> str:
    """Four scatter panels: positive, negative, independent, and uncorrelated parabola."""
    w, h = 440, 340
    out = [_svg_open(w, h, "Four scatter plots showing positive, negative, independent, and uncorrelated dependent data")]

    # Deterministic LCG for reproducible scatter draws
    seed = 202604
    def rand() -> float:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed / 0x7FFFFFFF

    def randn() -> float:
        u1 = max(1e-6, rand())
        u2 = rand()
        return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)

    panels = [
        (36, 30, "Positive (ρ ≈ +0.9)", "pos"),
        (238, 30, "Negative (ρ ≈ −0.9)", "neg"),
        (36, 188, "Independent (ρ ≈ 0)", "ind"),
        (238, 188, "Y = X² (dependent, ρ = 0)", "par"),
    ]
    pw, ph = 172, 118

    for px, py, title, kind in panels:
        out.append(f'  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="3" fill="#f8fafc" stroke="#cbd5e1"/>\n')
        out.append(f'  <text x="{px + pw / 2:.1f}" y="{py - 8}" text-anchor="middle" font-size="11" font-weight="600">{title}</text>\n')

        pts: list[tuple[float, float]] = []
        if kind == "par":
            for i in range(-14, 15):
                x = i / 14.0
                y = x * x
                pts.append((x, y))
        else:
            for _ in range(42):
                z1, z2 = randn(), randn()
                if kind == "pos":
                    x, y = z1, 0.9 * z1 + math.sqrt(1 - 0.81) * z2
                elif kind == "neg":
                    x, y = z1, -0.9 * z1 + math.sqrt(1 - 0.81) * z2
                else:
                    x, y = z1, z2
                pts.append((max(-2.6, min(2.6, x)), max(-2.6, min(2.6, y))))

        for x, y in pts:
            if kind == "par":
                cx = px + 14 + (x + 1.0) / 2.0 * (pw - 28)
                cy = py + ph - 14 - y * (ph - 28)
            else:
                cx = px + 12 + (x + 2.6) / 5.2 * (pw - 24)
                cy = py + ph - 12 - (y + 2.6) / 5.2 * (ph - 24)
            color = "#c2410c" if kind == "par" else "#2563b0"
            out.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.7" fill="{color}" opacity="0.82"/>\n')

    out.append("</svg>\n")
    return "".join(out)


def blitzstein_within_between_svg() -> str:
    """Schematic of within-group and between-group variance for three clusters X = 1, 2, 3."""
    w, h = 440, 260
    out = [_svg_open(w, h, "Three clusters labelled X=1, X=2, X=3 illustrating within-group and between-group variance")]

    # Group specs: (label, cx, mean_y, point_offsets)
    groups = [
        ("X = 1", 92, 162, [(-16, -24), (-4, -10), (14, -16), (-12, 14), (8, 22), (16, 4), (-2, 0)]),
        ("X = 2", 220, 102, [(-18, -18), (-2, -26), (16, -12), (-10, 12), (12, 18), (0, 2), (18, 8)]),
        ("X = 3", 348, 126, [(-14, -22), (2, -16), (16, -8), (-16, 10), (6, 20), (18, 12), (-4, -2)]),
    ]
    overall_mean = (162 + 102 + 126) / 3.0

    # Title
    out.append(f'  <text x="{w / 2:.1f}" y="22" text-anchor="middle" font-size="12" font-weight="600">Law of total variance: within + between</text>\n')

    # Overall mean dashed line
    out.append(f'  <line x1="36" y1="{overall_mean:.1f}" x2="{w - 28}" y2="{overall_mean:.1f}" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 3"/>\n')
    out.append(f'  <text x="32" y="{overall_mean + 4:.1f}" text-anchor="end" font-size="10" fill="#475569">E[Y]</text>\n')

    for label, cx, my, offsets in groups:
        # Cluster halo
        out.append(f'  <ellipse cx="{cx}" cy="{my}" rx="34" ry="38" fill="#dbeafe" opacity="0.45" stroke="#2563b0" stroke-width="1.1" stroke-dasharray="3 2"/>\n')
        # Between-group vertical arrow from overall mean to group mean
        out.append(f'  <line x1="{cx}" y1="{overall_mean:.1f}" x2="{cx}" y2="{my:.1f}" stroke="#c2410c" stroke-width="2"/>\n')
        # Group mean bar
        out.append(f'  <line x1="{cx - 22}" y1="{my}" x2="{cx + 22}" y2="{my}" stroke="#0f766e" stroke-width="2.2"/>\n')
        # Points
        for dx, dy in offsets:
            out.append(f'  <circle cx="{cx + dx}" cy="{my + dy}" r="3.4" fill="#2563b0"/>\n')
        # Group label
        out.append(f'  <text x="{cx}" y="218" text-anchor="middle" font-size="11" font-weight="600">{label}</text>\n')

    # Bottom annotations
    out.append('  <line x1="88" y1="240" x2="112" y2="240" stroke="#2563b0" stroke-width="1.6" stroke-dasharray="3 2"/>\n')
    out.append('  <text x="118" y="244" font-size="10.5" fill="#1a1a1a">E[Var(Y | X)]  (within groups)</text>\n')
    out.append('  <line x1="268" y1="240" x2="292" y2="240" stroke="#c2410c" stroke-width="2"/>\n')
    out.append('  <text x="298" y="244" font-size="10.5" fill="#1a1a1a">Var(E[Y | X])  (between groups)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def main() -> None:
    targets = {
        FIG / "entropy" / "shannon-binary-entropy.svg": binary_entropy_svg(),
        FIG / "cross-entropy" / "shannon-binary-entropy.svg": binary_entropy_svg(),
        FIG / "expectation" / "jensen.svg": jensen_svg(),
        FIG / "sampling" / "inverse-cdf.svg": inverse_cdf_svg(),
        FIG / "random-variables" / "relu-pushforward.svg": relu_pushforward_svg(),
        FIG / "gradients" / "finite-difference.svg": finite_difference_svg(),
        FIG / "entropy" / "shannon-grouping.svg": shannon_grouping_svg(),
        FIG / "expectation" / "grouping.svg": expectation_grouping_svg(),
        FIG / "expectation" / "linearity-table.svg": linearity_table_svg(),
        FIG / "random-variables" / "grinstead-square-uniform.svg": square_uniform_svg(),
        FIG / "mle" / "bishop-likelihood-heights.svg": likelihood_heights_svg(),
        FIG / "variance" / "grinstead-die-averages.svg": die_averages_svg(),
        FIG / "mle" / "fisher-equal-information.svg": fisher_equal_information_svg(),
        FIG / "mle" / "bishop-mixture-singularity.svg": bishop_mixture_singularity_svg(),
        FIG / "variance" / "blitzstein-correlation.svg": blitzstein_correlation_svg(),
        FIG / "variance" / "blitzstein-within-between.svg": blitzstein_within_between_svg(),
    }
    for path, content in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
