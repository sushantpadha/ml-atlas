#!/usr/bin/env python3
"""Generate exact mathematical SVGs for Part 5 chapters:
- public/figures/learned-masks/hard-concrete.svg
- public/figures/reverse-kl/minillm-fig2.svg
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def gaussian(x: float, mu: float, sigma: float) -> float:
    return math.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * math.sqrt(2.0 * math.pi))


def gen_hard_concrete() -> str:
    # Stretched concrete parameters from chapter text: l=-0.1, r=1.1, b=2/3, a=0
    l, r, b, a = -0.1, 1.1, 2.0 / 3.0, 0.0
    x0, x1 = 60.0, 420.0
    y_base, y_top = 128.0, 36.0
    span = r - l

    def sx(s_bar: float) -> float:
        return x0 + (s_bar - l) / span * (x1 - x0)

    # Stretched concrete density on (l, r)
    pts = []
    n = 80
    eps = 0.005
    vals = []
    for i in range(n + 1):
        sb = l + eps + (span - 2 * eps) * i / n
        u = (sb - l) / span
        logit_u = math.log(u / (1.0 - u))
        # density of Concrete(a, b) transformed linearly by span
        t = (b * logit_u - a)
        p_u = (b * math.exp(-t)) / (u * (1.0 - u) * (1.0 + math.exp(-t)) ** 2)
        p_sb = p_u / span
        vals.append((sb, p_sb))
    p_max = min(max(v[1] for v in vals), 3.0)
    for sb, p_sb in vals:
        yv = y_base - min(p_sb, p_max) / p_max * (y_base - y_top - 4.0)
        pts.append(f"{sx(sb):.1f},{yv:.1f}")

    # Lower panel: deterministic gate and P(z > 0) vs location a in [-3, 3]
    gate_pts = []
    prob_pts = []
    for i in range(61):
        ai = -3.0 + 6.0 * i / 60.0
        px = x0 + i / 60.0 * (x1 - x0)
        det = min(max(sigmoid(ai) * span + l, 0.0), 1.0)
        # P(z > 0) = sigmoid(a - b * log(-l / r))
        pz = sigmoid(ai - b * math.log(-l / r))
        gy = 256.0 - det * (256.0 - 184.0)
        py = 256.0 - pz * (256.0 - 184.0)
        gate_pts.append(f"{px:.1f},{gy:.1f}")
        prob_pts.append(f"{px:.1f},{py:.1f}")

    x_zero = sx(0.0)
    x_one = sx(1.0)
    x_l = sx(l)
    x_r = sx(r)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 285" font-family="IBM Plex Sans, sans-serif" font-size="10.5" fill="#1a1a1a">
  <rect width="460" height="285" fill="#fff"/>
  <text x="230" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Stretched concrete and hard-concrete densities (a = 0, b = 2/3)</text>
  <line x1="{x0:.0f}" y1="{y_base:.0f}" x2="{x1:.0f}" y2="{y_base:.0f}" stroke="#1a1a1a" stroke-width="1"/>
  <line x1="{x0:.0f}" y1="{y_top:.0f}" x2="{x0:.0f}" y2="{y_base:.0f}" stroke="#1a1a1a" stroke-width="1"/>
  <text x="{x_zero:.1f}" y="142" text-anchor="middle" font-size="9.5" fill="#475569">0</text>
  <text x="{x_one:.1f}" y="142" text-anchor="middle" font-size="9.5" fill="#475569">1</text>
  <text x="{x_l:.1f}" y="142" text-anchor="middle" font-size="9" fill="#94a3b8">l</text>
  <text x="{x_r:.1f}" y="142" text-anchor="middle" font-size="9" fill="#94a3b8">r</text>
  <polyline fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3" points="{' '.join(pts)}"/>
  <line x1="{x_zero:.1f}" y1="{y_base:.0f}" x2="{x_zero:.1f}" y2="54" stroke="#2563b0" stroke-width="3"/>
  <circle cx="{x_zero:.1f}" cy="54" r="3" fill="#2563b0"/>
  <line x1="{x_one:.1f}" y1="{y_base:.0f}" x2="{x_one:.1f}" y2="54" stroke="#2563b0" stroke-width="3"/>
  <circle cx="{x_one:.1f}" cy="54" r="3" fill="#2563b0"/>
  <text x="415" y="48" text-anchor="end" font-size="9.5" fill="#2563b0">point masses at 0, 1</text>

  <text x="230" y="168" text-anchor="middle" font-size="11.5" font-weight="600">Gate value and P(z &gt; 0) vs location a</text>
  <line x1="60" y1="256" x2="420" y2="256" stroke="#1a1a1a" stroke-width="1"/>
  <line x1="60" y1="184" x2="60" y2="256" stroke="#1a1a1a" stroke-width="1"/>
  <text x="52" y="259" text-anchor="end" font-size="9" fill="#475569">0</text>
  <text x="52" y="188" text-anchor="end" font-size="9" fill="#475569">1</text>
  <text x="60" y="270" text-anchor="middle" font-size="9" fill="#475569">-3</text>
  <text x="240" y="270" text-anchor="middle" font-size="9" fill="#475569">0</text>
  <text x="420" y="270" text-anchor="middle" font-size="9" fill="#475569">+3</text>
  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{' '.join(gate_pts)}"/>
  <polyline fill="none" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="5 3" points="{' '.join(prob_pts)}"/>
  <text x="305" y="220" font-size="9.5" fill="#2563b0">deterministic gate</text>
  <text x="115" y="200" font-size="9.5" fill="#0f766e">P(z &gt; 0)</text>
</svg>
"""


def gen_reverse_kl() -> str:
    # 3-component Gaussian mixture target p(x)
    comps = [(0.22, -2.6, 0.55), (0.56, 0.0, 0.60), (0.22, 2.3, 0.55)]
    def p(x: float) -> float:
        return sum(w * gaussian(x, m, s) for w, m, s in comps)

    # Exact forward KL fit (moment matching: mean and variance of p)
    mu_f = sum(w * m for w, m, _ in comps)
    var_f = sum(w * (s * s + (m - mu_f) ** 2) for w, m, s in comps)
    sigma_f = math.sqrt(var_f)

    # Reverse KL fit concentrates on the dominant mode (m=0, s=0.60)
    mu_r, sigma_r = 0.0, 0.60

    xs = [-5.0 + 10.0 * i / 160.0 for i in range(161)]
    p_vals = [p(x) for x in xs]
    f_vals = [gaussian(x, mu_f, sigma_f) for x in xs]
    r_vals = [gaussian(x, mu_r, sigma_r) for x in xs]

    # Scale y so that ALL three curves fit cleanly inside [y_top, y_base]
    y_max = max(max(p_vals), max(f_vals), max(r_vals))
    x0, x1 = 40.0, 420.0
    y_top, y_base = 38.0, 148.0

    def pt_str(vals):
        out = []
        for x, v in zip(xs, vals):
            px = x0 + (x + 5.0) / 10.0 * (x1 - x0)
            py = y_base - (v / y_max) * (y_base - y_top)
            out.append(f"{px:.1f},{py:.1f}")
        return " ".join(out)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 185" font-family="IBM Plex Sans, sans-serif" font-size="10" fill="#1a1a1a">
  <rect width="460" height="185" fill="#fff"/>
  <text x="230" y="18" text-anchor="middle" font-size="11.5" font-weight="600">Forward KL (mean-seeking) vs Reverse KL (mode-seeking)</text>
  <line x1="40" y1="148" x2="420" y2="148" stroke="#1a1a1a" stroke-width="1"/>
  <polyline fill="none" stroke="#2563b0" stroke-width="2" points="{pt_str(p_vals)}"/>
  <polyline fill="none" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="5 3" points="{pt_str(f_vals)}"/>
  <polyline fill="none" stroke="#15803d" stroke-width="1.8" stroke-dasharray="2 2" points="{pt_str(r_vals)}"/>
  <text x="415" y="42" text-anchor="end" font-size="9.5" fill="#2563b0">— target mixture p</text>
  <text x="415" y="56" text-anchor="end" font-size="9.5" fill="#dc2626">-- forward KL fit (wide)</text>
  <text x="415" y="70" text-anchor="end" font-size="9.5" fill="#15803d">·· reverse KL fit (dominant mode)</text>
  <text x="230" y="172" text-anchor="middle" font-size="9.5" fill="#475569">Illustrative 3-component Gaussian mixture and single-Gaussian fits.</text>
</svg>
"""


def main() -> None:
    (ROOT / "public/figures/learned-masks/hard-concrete.svg").write_text(gen_hard_concrete(), encoding="utf-8")
    (ROOT / "public/figures/reverse-kl/minillm-fig2.svg").write_text(gen_reverse_kl(), encoding="utf-8")
    print("Wrote hard-concrete.svg and minillm-fig2.svg")


if __name__ == "__main__":
    main()
