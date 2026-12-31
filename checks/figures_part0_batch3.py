#!/usr/bin/env python3
"""Generate original SVG replacements for Part 0 batch 3 figures (issue #5).

Separate generator from checks/figures_part0.py to avoid merge conflicts with
PR #49. Uses the same light-card, high-contrast styling for legibility in both
light and dark page themes.
"""

from __future__ import annotations

import math
import random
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


def tinyclip_batch_svg() -> str:
    """Schematic of teacher and student B x B similarity matrices."""
    w, h = 620, 250
    out = [_svg_open(w, h, "Teacher and student B by B similarity matrices")]
    # Two panels: Teacher (left) and Student (right)
    panels = [
        (24, "Teacher (frozen)", "#2563b0", "#dbeafe"),
        (332, "Student", "#c2410c", "#ffedd5"),
    ]
    for x0, label, accent, tint in panels:
        out.append(f'  <text x="{x0 + 132}" y="26" text-anchor="middle" font-size="12" font-weight="600" fill="{accent}">{label}</text>\n')
        # Image & caption encoder boxes
        out.append(f'  <rect x="{x0}" y="44" width="76" height="36" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>\n')
        out.append(f'  <text x="{x0 + 38}" y="60" text-anchor="middle" font-size="10">B images</text>\n')
        out.append(f'  <text x="{x0 + 38}" y="73" text-anchor="middle" font-size="9" fill="#475569">encoder</text>\n')
        out.append(f'  <rect x="{x0}" y="102" width="76" height="36" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>\n')
        out.append(f'  <text x="{x0 + 38}" y="118" text-anchor="middle" font-size="10">B captions</text>\n')
        out.append(f'  <text x="{x0 + 38}" y="131" text-anchor="middle" font-size="9" fill="#475569">encoder</text>\n')
        # Arrows into B x B matrix
        mx, my, msize, cell = x0 + 112, 48, 128, 32
        out.append(f'  <line x1="{x0 + 76}" y1="62" x2="{mx - 6}" y2="{my + 36}" stroke="#64748b" stroke-width="1.3"/>\n')
        out.append(f'  <line x1="{x0 + 76}" y1="120" x2="{mx - 6}" y2="{my + 92}" stroke="#64748b" stroke-width="1.3"/>\n')
        # Matrix cells (4x4 schematic representing B x B)
        out.append(f'  <rect x="{mx}" y="{my}" width="{msize}" height="{msize}" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>\n')
        # Highlight row 1 and col 1
        out.append(f'  <rect x="{mx}" y="{my + cell}" width="{msize}" height="{cell}" fill="{tint}"/>\n')
        out.append(f'  <rect x="{mx + cell}" y="{my}" width="{cell}" height="{msize}" fill="{tint}"/>\n')
        # Diagonal emphasis
        for i in range(4):
            cx, cy = mx + i * cell, my + i * cell
            fill = accent if i == 1 else "#e2e8f0"
            out.append(f'  <rect x="{cx + 2}" y="{cy + 2}" width="{cell - 4}" height="{cell - 4}" rx="2" fill="{fill}" opacity="0.85"/>\n')
        # Grid lines
        for i in range(1, 4):
            out.append(f'  <line x1="{mx + i * cell}" y1="{my}" x2="{mx + i * cell}" y2="{my + msize}" stroke="#cbd5e1" stroke-width="1"/>\n')
            out.append(f'  <line x1="{mx}" y1="{my + i * cell}" x2="{mx + msize}" y2="{my + i * cell}" stroke="#cbd5e1" stroke-width="1"/>\n')
        out.append(f'  <text x="{mx + msize / 2}" y="{my + msize + 18}" text-anchor="middle" font-size="10" fill="#334155">B x B similarity matrix</text>\n')
        out.append(f'  <text x="{mx + msize / 2}" y="{my + msize + 32}" text-anchor="middle" font-size="9.5" fill="{accent}">softmax over whole row &amp; col</text>\n')
    # Distillation arrow between teacher and student matrices
    out.append('  <line x1="274" y1="112" x2="318" y2="112" stroke="#475569" stroke-width="1.6" stroke-dasharray="4 3"/>\n')
    out.append('  <polygon points="318,112 311,108 311,116" fill="#475569"/>\n')
    out.append('  <text x="296" y="102" text-anchor="middle" font-size="9.5" fill="#475569">KL</text>\n')
    out.append('  <text x="310" y="232" text-anchor="middle" font-size="10" fill="#475569">Each highlighted row and column is normalised over all B pairs in the batch.</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def batch_laws_svg() -> str:
    """Two bar charts: concept-b count in B=2 batch, and P(concept b) across 3 constructions."""
    w, h = 480, 320
    out = [_svg_open(w, h, "Sampling batch laws and data construction probabilities")]
    # Top chart: P(count of b in B=2)
    ml, mr, mt, ph = 58, 28, 28, 96
    pw = w - ml - mr
    out.append(f'  <text x="{ml + pw / 2}" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Count of concept-b pairs in a batch of 2 from {{a, a, a, b}}</text>\n')
    y_max = 0.65
    for yv in (0.0, 0.2, 0.4, 0.6):
        y = mt + (1.0 - yv / y_max) * ph
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="10" fill="#475569">{yv:.1f}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{mt + ph}" x2="{w - mr}" y2="{mt + ph}" stroke="#334155" stroke-width="1.2"/>\n')
    data = [(0, 9 / 16, 0.5, "9/16", "1/2"), (1, 6 / 16, 0.5, "6/16", "1/2"), (2, 1 / 16, 0.0, "1/16", "0")]
    for idx, (k, wr, wor, lwr, lwor) in enumerate(data):
        cx = ml + (idx + 0.5) * (pw / 3)
        bw = 38
        # with replacement
        h1 = (wr / y_max) * ph
        out.append(f'  <rect x="{cx - bw - 3:.1f}" y="{mt + ph - h1:.1f}" width="{bw}" height="{h1:.1f}" fill="#2563b0" rx="2"/>\n')
        out.append(f'  <text x="{cx - bw / 2 - 3:.1f}" y="{mt + ph - h1 - 4:.1f}" text-anchor="middle" font-size="9.5" fill="#2563b0">{lwr}</text>\n')
        # without replacement
        h2 = (wor / y_max) * ph
        out.append(f'  <rect x="{cx + 3:.1f}" y="{mt + ph - h2:.1f}" width="{bw}" height="{h2:.1f}" fill="#c2410c" rx="2"/>\n')
        out.append(f'  <text x="{cx + bw / 2 + 3:.1f}" y="{mt + ph - h2 - 4:.1f}" text-anchor="middle" font-size="9.5" fill="#c2410c">{lwor}</text>\n')
        out.append(f'  <text x="{cx:.1f}" y="{mt + ph + 14}" text-anchor="middle" font-size="10">{k}</text>\n')
    # Legend
    out.append(f'  <rect x="{w - mr - 170}" y="{mt + 2}" width="10" height="10" fill="#2563b0" rx="1"/>\n')
    out.append(f'  <text x="{w - mr - 156}" y="{mt + 11}" font-size="9.5">with repl.</text>\n')
    out.append(f'  <rect x="{w - mr - 92}" y="{mt + 2}" width="10" height="10" fill="#c2410c" rx="1"/>\n')
    out.append(f'  <text x="{w - mr - 78}" y="{mt + 11}" font-size="9.5">without repl.</text>\n')

    # Bottom chart: P(concept b) under three constructions
    mt2, ph2 = 186, 92
    out.append(f'  <text x="{ml + pw / 2}" y="174" text-anchor="middle" font-size="11.5" font-weight="600">Probability of concept b in one draw under three constructions</text>\n')
    y_max2 = 0.42
    for yv in (0.0, 0.1, 0.2, 0.3, 0.4):
        y = mt2 + (1.0 - yv / y_max2) * ph2
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="10" fill="#475569">{yv:.1f}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{mt2 + ph2}" x2="{w - mr}" y2="{mt2 + ph2}" stroke="#334155" stroke-width="1.2"/>\n')
    c_data = [("Uniform pairs", 0.25, "1/4"), ("Deduplicated", 1 / 3, "1/3"), ("Concept-balanced", 1 / 3, "1/3")]
    for idx, (label, val, txt) in enumerate(c_data):
        cx = ml + (idx + 0.5) * (pw / 3)
        bw = 56
        bh = (val / y_max2) * ph2
        out.append(f'  <rect x="{cx - bw / 2:.1f}" y="{mt2 + ph2 - bh:.1f}" width="{bw}" height="{bh:.1f}" fill="#0f766e" rx="2"/>\n')
        out.append(f'  <text x="{cx:.1f}" y="{mt2 + ph2 - bh - 4:.1f}" text-anchor="middle" font-size="10" fill="#0f766e" font-weight="600">{txt}</text>\n')
        out.append(f'  <text x="{cx:.1f}" y="{mt2 + ph2 + 15}" text-anchor="middle" font-size="10">{label}</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def _binom_pmf(n: int, p: float) -> list[float]:
    q = 1.0 - p
    log_q = math.log(q)
    log_p = math.log(p)
    log_nf = math.lgamma(n + 1)
    probs = []
    for k in range(n + 1):
        lp = log_nf - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * log_p + (n - k) * log_q
        probs.append(math.exp(lp))
    return probs


def row_coverage_svg() -> str:
    """Exact coverage of nominal 95% CI in the two-pair toy (K ~ Binomial(n, 5/8))."""
    w, h = 500, 270
    ml, mr, mt, mb = 56, 24, 28, 44
    pw, ph = w - ml - mr, h - mt - mb
    p = 5.0 / 8.0
    z = 1.96
    ns = list(range(10, 201, 2))
    cov_b, cov_r = [], []
    for n in ns:
        probs = _binom_pmf(n, p)
        cb = 0.0
        cr = 0.0
        for k, pk in enumerate(probs):
            phat = k / n
            if n <= 1:
                continue
            # Sample variance of Bernoulli(k/n) with denominator n-1 vs 2n-1
            ss = k * (1.0 - phat) ** 2 + (n - k) * phat ** 2
            se_b = math.sqrt(ss / ((n - 1) * n))
            se_r = se_b * math.sqrt((n - 1) / (2 * n - 1))
            if abs(phat - p) <= z * se_b:
                cb += pk
            if abs(phat - p) <= z * se_r:
                cr += pk
        cov_b.append(cb)
        cov_r.append(cr)

    def sx(n: float) -> float:
        return ml + (n - 10) / 190 * pw

    def sy(c: float) -> float:
        return mt + (1.0 - (c - 0.75) / 0.25) * ph

    out = [_svg_open(w, h, "Exact coverage of nominal 95% interval over batches versus rows")]
    for yv in (0.75, 0.80, 0.85, 0.90, 0.95, 1.00):
        y = sy(yv)
        out.append(f'  <line x1="{ml}" y1="{y:.1f}" x2="{w - mr}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>\n')
        out.append(f'  <text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="10" fill="#475569">{yv:.2f}</text>\n')
    for xv in (20, 60, 100, 140, 180):
        x = sx(xv)
        out.append(f'  <line x1="{x:.1f}" y1="{mt}" x2="{x:.1f}" y2="{h - mb}" stroke="#f1f5f9" stroke-width="1"/>\n')
        out.append(f'  <text x="{x:.1f}" y="{h - mb + 15}" text-anchor="middle" font-size="10" fill="#475569">{xv}</text>\n')
    out.append(f'  <line x1="{ml}" y1="{mt}" x2="{ml}" y2="{h - mb}" stroke="#334155" stroke-width="1.2"/>\n')
    out.append(f'  <line x1="{ml}" y1="{h - mb}" x2="{w - mr}" y2="{h - mb}" stroke="#334155" stroke-width="1.2"/>\n')

    # Reference lines at 0.95 and 0.834
    out.append(f'  <line x1="{ml}" y1="{sy(0.95):.1f}" x2="{w - mr}" y2="{sy(0.95):.1f}" stroke="#2563b0" stroke-width="1" stroke-dasharray="3 3" opacity="0.5"/>\n')
    out.append(f'  <line x1="{ml}" y1="{sy(0.834):.1f}" x2="{w - mr}" y2="{sy(0.834):.1f}" stroke="#c2410c" stroke-width="1" stroke-dasharray="3 3" opacity="0.5"/>\n')

    pts_b = " ".join(f"{sx(n):.1f},{sy(c):.1f}" for n, c in zip(ns, cov_b))
    pts_r = " ".join(f"{sx(n):.1f},{sy(c):.1f}" for n, c in zip(ns, cov_r))
    out.append(f'  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{pts_b}"/>\n')
    out.append(f'  <polyline fill="none" stroke="#c2410c" stroke-width="2" stroke-dasharray="5 3" points="{pts_r}"/>\n')

    # Legend
    out.append(f'  <line x1="{ml + 12}" y1="{mt + 12}" x2="{ml + 34}" y2="{mt + 12}" stroke="#2563b0" stroke-width="2"/>\n')
    out.append(f'  <text x="{ml + 40}" y="{mt + 16}" font-size="10">SE over batches (~0.95)</text>\n')
    out.append(f'  <line x1="{ml + 190}" y1="{mt + 12}" x2="{ml + 212}" y2="{mt + 12}" stroke="#c2410c" stroke-width="2" stroke-dasharray="5 3"/>\n')
    out.append(f'  <text x="{ml + 218}" y="{mt + 16}" font-size="10">SE over rows (~0.83)</text>\n')

    out.append(f'  <text x="{ml + pw / 2}" y="{h - 10}" text-anchor="middle" font-size="11.5">Number of batches n</text>\n')
    out.append(f'  <text transform="translate(15,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5">Coverage</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def rare_loss_svg() -> str:
    """Exact distribution of sample mean for rare-loss law at n=1000 and n=10000."""
    w, h = 540, 250
    out = [_svg_open(w, h, "Exact distribution of sample mean for rare-loss law at n=1000 and n=10000")]
    panels = [
        (46, 224, 1000, 0.001, 0.5, 50.5, 0.42, "n = 1,000 draws", 5),
        (304, 212, 10000, 0.001, 0.5, 50.5, 0.14, "n = 10,000 draws", 22),
    ]
    mt, ph = 34, 168
    for x0, pw, n, p, lo, hi, ymax, title, kmax in panels:
        out.append(f'  <text x="{x0 + pw / 2}" y="20" text-anchor="middle" font-size="11.5" font-weight="600">{title}</text>\n')
        probs = _binom_pmf(n, p)
        # x range in terms of sample mean
        x_min, x_max = 0.48, lo + (kmax / n) * (hi - lo) + 0.015
        for yv in (0.0, ymax * 0.5, ymax):
            y = mt + (1.0 - yv / ymax) * ph
            out.append(f'  <line x1="{x0}" y1="{y:.1f}" x2="{x0 + pw}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>\n')
            out.append(f'  <text x="{x0 - 6}" y="{y + 4:.1f}" text-anchor="end" font-size="9.5" fill="#475569">{yv:.2f}</text>\n')
        out.append(f'  <line x1="{x0}" y1="{mt + ph}" x2="{x0 + pw}" y2="{mt + ph}" stroke="#334155" stroke-width="1.2"/>\n')
        for k in range(kmax + 1):
            mean = lo + (k / n) * (hi - lo)
            cx = x0 + (mean - x_min) / (x_max - x_min) * pw
            bh = min(ph, (probs[k] / ymax) * ph)
            bw = max(3.5, pw / (kmax + 3) * 0.72)
            out.append(f'  <rect x="{cx - bw / 2:.1f}" y="{mt + ph - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#2563b0" rx="1"/>\n')
        # True mean dashed line at 0.55
        mx = x0 + (0.55 - x_min) / (x_max - x_min) * pw
        out.append(f'  <line x1="{mx:.1f}" y1="{mt}" x2="{mx:.1f}" y2="{mt + ph}" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="4 3"/>\n')
        out.append(f'  <text x="{mx + 4:.1f}" y="{mt + 12}" font-size="9.5" fill="#c2410c">0.55</text>\n')
        for tick in (0.50, 0.55, 0.60, 0.65):
            if x_min <= tick <= x_max:
                tx = x0 + (tick - x_min) / (x_max - x_min) * pw
                out.append(f'  <text x="{tx:.1f}" y="{mt + ph + 15}" text-anchor="middle" font-size="9.5" fill="#475569">{tick:.2f}</text>\n')
        out.append(f'  <text x="{x0 + pw / 2}" y="{h - 14}" text-anchor="middle" font-size="10.5">Sample mean</text>\n')
    out.append(f'  <text transform="translate(14,{mt + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="10.5">Probability</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def paninski_plugin_bias_svg() -> str:
    """Simulated plug-in entropy histograms for Uniform(500) at n=10, 100, 500, 1000."""
    rng = random.Random(20261231)
    m = 500
    true_h = math.log2(m)
    w, h = 560, 310
    out = [_svg_open(w, h, "Plug-in entropy sampling distributions for uniform law on 500 outcomes")]
    configs = [
        (46, 28, 10, 2.5, 9.2),
        (304, 28, 100, 5.8, 9.2),
        (46, 178, 500, 7.6, 9.2),
        (304, 178, 1000, 8.2, 9.2),
    ]
    pw, ph = 228, 92
    trials = 400
    for x0, y0, n, xmin, xmax in configs:
        vals = []
        for _ in range(trials):
            counts: dict[int, int] = {}
            for _ in range(n):
                k = rng.randrange(m)
                counts[k] = counts.get(k, 0) + 1
            ent = -sum((c / n) * math.log2(c / n) for c in counts.values())
            vals.append(ent)
        nbins = 18
        bins = [0] * nbins
        for v in vals:
            bi = int((v - xmin) / (xmax - xmin) * nbins)
            if 0 <= bi < nbins:
                bins[bi] += 1
        bmax = max(bins) or 1
        out.append(f'  <text x="{x0 + pw / 2}" y="{y0 - 6}" text-anchor="middle" font-size="11" font-weight="600">n = {n} (mean = {sum(vals)/len(vals):.2f} bits)</text>\n')
        out.append(f'  <line x1="{x0}" y1="{y0 + ph}" x2="{x0 + pw}" y2="{y0 + ph}" stroke="#334155" stroke-width="1.2"/>\n')
        bw = pw / nbins
        for bi, cnt in enumerate(bins):
            bh = (cnt / bmax) * (ph - 10)
            out.append(f'  <rect x="{x0 + bi * bw + 0.8:.1f}" y="{y0 + ph - bh:.1f}" width="{max(1.0, bw - 1.6):.1f}" height="{bh:.1f}" fill="#2563b0" opacity="0.85"/>\n')
        # True entropy dot at 8.97 bits
        tx = x0 + (true_h - xmin) / (xmax - xmin) * pw
        out.append(f'  <circle cx="{tx:.1f}" cy="{y0 + ph}" r="4" fill="#c2410c"/>\n')
        out.append(f'  <line x1="{tx:.1f}" y1="{y0}" x2="{tx:.1f}" y2="{y0 + ph}" stroke="#c2410c" stroke-width="1.2" stroke-dasharray="3 3"/>\n')
        out.append(f'  <text x="{x0}" y="{y0 + ph + 14}" font-size="9.5" fill="#475569">{xmin:.1f}</text>\n')
        out.append(f'  <text x="{x0 + pw}" y="{y0 + ph + 14}" text-anchor="end" font-size="9.5" fill="#475569">{xmax:.1f}</text>\n')
    out.append(f'  <text x="{w / 2}" y="{h - 10}" text-anchor="middle" font-size="10.5" fill="#475569">Plug-in entropy estimate (bits); dashed line marks true H = {true_h:.2f} bits</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def gneiting_brier_log_svg() -> str:
    """2x2 plot of Brier (-B/2) and log proper scoring rules (rewards)."""
    w, h = 540, 320
    out = [_svg_open(w, h, "Brier and logarithmic proper scores as rewards")]
    pw, ph = 216, 106
    xs = [i / 100 for i in range(1, 100)]

    def draw_panel(x0: float, y0: float, title: str, ymin: float, ymax: float, curves: list[tuple[list[tuple[float, float]], str, str]]) -> None:
        out.append(f'  <text x="{x0 + pw / 2}" y="{y0 - 6}" text-anchor="middle" font-size="11" font-weight="600">{title}</text>\n')
        # Zero/grid
        for yv in (ymin, (ymin + ymax) / 2, ymax):
            y = y0 + (1.0 - (yv - ymin) / (ymax - ymin)) * ph
            out.append(f'  <line x1="{x0}" y1="{y:.1f}" x2="{x0 + pw}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>\n')
            out.append(f'  <text x="{x0 - 6}" y="{y + 4:.1f}" text-anchor="end" font-size="9.5" fill="#475569">{yv:.1f}</text>\n')
        out.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="#94a3b8" stroke-width="1"/>\n')
        for pts, color, dash in curves:
            d = f' stroke-dasharray="{dash}"' if dash else ""
            pstr = " ".join(
                f"{x0 + x * pw:.1f},{y0 + (1.0 - (max(ymin, min(ymax, y)) - ymin) / (ymax - ymin)) * ph:.1f}"
                for x, y in pts
            )
            out.append(f'  <polyline fill="none" stroke="{color}" stroke-width="2"{d} points="{pstr}"/>\n')
        for tick in (0.0, 0.5, 1.0):
            out.append(f'  <text x="{x0 + tick * pw:.1f}" y="{y0 + ph + 13}" text-anchor="middle" font-size="9.5" fill="#475569">{tick:g}</text>\n')

    # Top-left: Brier expected honest reward = -p(1-p)
    draw_panel(46, 28, "Brier: expected honest reward", -0.3, 0.0, [([(p, -p * (1 - p)) for p in xs], "#2563b0", "")])
    # Top-right: Log expected honest reward = p log p + (1-p) log(1-p)
    draw_panel(304, 28, "Log: expected honest reward", -0.75, 0.0, [([(p, p * math.log(p) + (1 - p) * math.log(1 - p)) for p in xs], "#2563b0", "")])
    # Bottom-left: Brier reward when event occurs (solid) / does not (dashed)
    draw_panel(
        46, 178, "Brier: reward vs forecast q", -1.05, 0.05,
        [([(q, -((1 - q) ** 2)) for q in xs], "#0f766e", ""), ([(q, -(q ** 2)) for q in xs], "#c2410c", "5 3")],
    )
    # Bottom-right: Log reward when event occurs (solid) / does not (dashed)
    draw_panel(
        304, 178, "Log: reward vs forecast q", -4.2, 0.1,
        [([(q, math.log(q)) for q in xs], "#0f766e", ""), ([(q, math.log(1 - q)) for q in xs], "#c2410c", "5 3")],
    )
    out.append(f'  <text x="{w / 2}" y="{h - 8}" text-anchor="middle" font-size="10.5" fill="#475569">Forecast probability q (solid: event occurs; dashed: does not occur)</text>\n')
    out.append("</svg>\n")
    return "".join(out)


def deletang_arithmetic_coding_svg() -> str:
    """Schematic of four-step arithmetic coding interval subdivision."""
    w, h = 560, 220
    out = [_svg_open(w, h, "Arithmetic coding repeated interval subdivision")]
    steps = [
        ("Step 1: 'a'", [(0.0, 0.5, "a", "#2563b0"), (0.5, 0.8, "b", "#0f766e"), (0.8, 1.0, "c", "#c2410c")], 0.0, 0.5, "0..."),
        ("Step 2: 'b'", [(0.0, 0.5, "a", "#2563b0"), (0.5, 0.8, "b", "#0f766e"), (0.8, 1.0, "c", "#c2410c")], 0.5, 0.8, "01..."),
        ("Step 3: 'a'", [(0.0, 0.5, "a", "#2563b0"), (0.5, 0.8, "b", "#0f766e"), (0.8, 1.0, "c", "#c2410c")], 0.0, 0.5, "010..."),
        ("Step 4: 'c'", [(0.0, 0.5, "a", "#2563b0"), (0.5, 0.8, "b", "#0f766e"), (0.8, 1.0, "c", "#c2410c")], 0.8, 1.0, "0101010"),
    ]
    pw, ph = 116, 120
    y0 = 42
    for idx, (label, segs, sel_lo, sel_hi, bits) in enumerate(steps):
        x0 = 24 + idx * 134
        out.append(f'  <text x="{x0 + pw / 2}" y="26" text-anchor="middle" font-size="11" font-weight="600">{label}</text>\n')
        for lo, hi, sym, color in segs:
            sy = y0 + lo * ph
            sh = (hi - lo) * ph
            op = "0.9" if (lo == sel_lo and hi == sel_hi) else "0.28"
            out.append(f'  <rect x="{x0}" y="{sy:.1f}" width="{pw}" height="{sh:.1f}" fill="{color}" opacity="{op}" stroke="#ffffff" stroke-width="1"/>\n')
            out.append(f'  <text x="{x0 + pw / 2}" y="{sy + sh / 2 + 4:.1f}" text-anchor="middle" font-size="11" font-weight="600" fill="#1a1a1a">{sym}</text>\n')
        out.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="#334155" stroke-width="1.2"/>\n')
        out.append(f'  <text x="{x0 + pw / 2}" y="{y0 + ph + 20}" text-anchor="middle" font-size="10" fill="#475569">bits: {bits}</text>\n')
        if idx < 3:
            out.append(f'  <line x1="{x0 + pw + 2}" y1="{y0 + (sel_lo + sel_hi) / 2 * ph:.1f}" x2="{x0 + 132}" y2="{y0 + ph / 2:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3 2"/>\n')
    out.append(f'  <text x="{w / 2}" y="{h - 12}" text-anchor="middle" font-size="10" fill="#475569">Each symbol narrows the active interval in proportion to its probability, determining output bits.</text>\n')
    out.append("</svg>\n")
    return "".join(out)


OUTPUTS = {
    "expectation/tinyclip-batch.svg": tinyclip_batch_svg,
    "sampling/batch-laws.svg": batch_laws_svg,
    "monte-carlo/row-coverage.svg": row_coverage_svg,
    "monte-carlo/rare-loss.svg": rare_loss_svg,
    "entropy/paninski-plugin-bias.svg": paninski_plugin_bias_svg,
    "cross-entropy/gneiting-brier-log.svg": gneiting_brier_log_svg,
    "cross-entropy/deletang-arithmetic-coding.svg": deletang_arithmetic_coding_svg,
}


def main() -> None:
    for rel, fn in OUTPUTS.items():
        path = FIG / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(fn(), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
