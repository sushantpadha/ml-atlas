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


def main() -> None:
    targets = {
        FIG / "entropy" / "shannon-binary-entropy.svg": binary_entropy_svg(),
        FIG / "cross-entropy" / "shannon-binary-entropy.svg": binary_entropy_svg(),
        FIG / "expectation" / "jensen.svg": jensen_svg(),
        FIG / "sampling" / "inverse-cdf.svg": inverse_cdf_svg(),
        FIG / "random-variables" / "relu-pushforward.svg": relu_pushforward_svg(),
        FIG / "gradients" / "finite-difference.svg": finite_difference_svg(),
    }
    for path, content in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
