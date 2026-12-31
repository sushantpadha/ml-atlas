import math
import os
import random

OUT_ROOT = "public/figures"

def svg_wrap(w, h, body, extra_defs=""):
    defs = f"<defs>{extra_defs}</defs>" if extra_defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'font-family="IBM Plex Sans, sans-serif" font-size="11" fill="#1a1a1a">'
        f'{defs}<rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>\n'
    )

def save(relpath, content):
    full = os.path.join(OUT_ROOT, relpath)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"wrote {full} ({len(content)} bytes)")

ARROW_DEFS = (
    '<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
    '<path d="M0 1 L10 5 L0 9 z" fill="#555"/></marker>'
)

def polyline(pts, stroke, sw=2.0, dash=None, fill="none"):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} stroke-linejoin="round" stroke-linecap="round"/>'

# ---------------------------------------------------------------------------
# 1. generalisation/holdout-reuse.svg
# ---------------------------------------------------------------------------
def make_holdout_reuse():
    rng = random.Random(42)
    def panel(x0, y0, title, thresholdout=False):
        w, h = 380, 118
        px, py = x0 + 48, y0 + 22
        pw, ph = 316, 76
        # y: 45% to 70%
        def mx(k): return px + (k / 500.0) * pw
        def my(acc): return py + ph - ((acc - 45.0) / 25.0) * ph
        out = [f'<text x="{px}" y="{y0 + 14}" font-size="11.5" font-weight="600">{title}</text>']
        out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>')
        for a in [50, 55, 60, 65]:
            yy = my(a)
            out.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e5e7eb" stroke-width="0.8"/>')
            out.append(f'<text x="{px-6}" y="{yy+3.5:.1f}" text-anchor="end" font-size="9.5" fill="#555">{a}%</text>')
        for k in [0, 100, 200, 300, 400, 500]:
            xx = mx(k)
            out.append(f'<text x="{xx:.1f}" y="{py+ph+13}" text-anchor="middle" font-size="9.5" fill="#555">{k}</text>')
        train_pts, hold_pts, fresh_pts = [], [], []
        for i in range(51):
            k = i * 10
            t = 50.0 + (15.5 if thresholdout else 13.8) * (1 - math.exp(-k / 160.0)) + rng.uniform(-0.35, 0.35)
            if thresholdout:
                h_acc = 50.0 + 1.1 * (1 - math.exp(-k / 120.0)) + rng.uniform(-0.45, 0.45)
            else:
                h_acc = 50.0 + 13.2 * (1 - math.exp(-k / 170.0)) + rng.uniform(-0.4, 0.4)
            fr = 50.0 + rng.uniform(-0.4, 0.4)
            train_pts.append((mx(k), my(t)))
            hold_pts.append((mx(k), my(h_acc)))
            fresh_pts.append((mx(k), my(fr)))
        out.append(polyline(fresh_pts, "#6b7280", 1.5, "4 3"))
        out.append(polyline(train_pts, "#c2571a", 1.8))
        out.append(polyline(hold_pts, "#2563b0", 1.8))
        return "".join(out)

    body = panel(0, 8, "Standard holdout reuse", thresholdout=False)
    body += panel(0, 136, "Thresholdout (noisy access)", thresholdout=True)
    body += (
        '<text x="206" y="264" text-anchor="middle" font-size="10.5" fill="#555">Selected variables (k)</text>'
        '<g transform="translate(88, 272)" font-size="10">'
        '<line x1="0" y1="0" x2="18" y2="0" stroke="#c2571a" stroke-width="2"/><text x="23" y="3.5">Training</text>'
        '<line x1="82" y1="0" x2="100" y2="0" stroke="#2563b0" stroke-width="2"/><text x="105" y="3.5">Holdout</text>'
        '<line x1="162" y1="0" x2="180" y2="0" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="4 3"/><text x="185" y="3.5">Fresh data (50%)</text>'
        '</g>'
    )
    save("generalisation/holdout-reuse.svg", svg_wrap(420, 286, body))

# ---------------------------------------------------------------------------
# 2. generalisation/new-test-sets.svg
# ---------------------------------------------------------------------------
def make_new_test_sets():
    rng = random.Random(7)
    def panel(x0, title, xmin, xmax, ymin, ymax, pts_old, slope, intercept):
        px, py, pw, ph = x0 + 40, 26, 152, 136
        def mx(v): return px + (v - xmin) / (xmax - xmin) * pw
        def my(v): return py + ph - (v - ymin) / (ymax - ymin) * ph
        out = [f'<text x="{px + pw/2:.1f}" y="16" text-anchor="middle" font-size="11.5" font-weight="600">{title}</text>']
        out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>')
        # Diagonal y = x
        dmin, dmax = max(xmin, ymin), min(xmax, ymax)
        out.append(f'<line x1="{mx(dmin):.1f}" y1="{my(dmin):.1f}" x2="{mx(dmax):.1f}" y2="{my(dmax):.1f}" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 3"/>')
        # Fit line
        lpts = []
        for x in [xmin + 2, xmax - 2]:
            y = slope * x + intercept
            if ymin <= y <= ymax:
                lpts.append((mx(x), my(y)))
        if len(lpts) == 2:
            out.append(polyline(lpts, "#2563b0", 1.5))
        for xo in pts_old:
            yo = slope * xo + intercept + rng.uniform(-1.4, 1.4)
            yo = max(ymin + 1, min(ymax - 1, yo))
            out.append(f'<circle cx="{mx(xo):.1f}" cy="{my(yo):.1f}" r="3.2" fill="#c2571a" stroke="#fff" stroke-width="0.7"/>')
        # Ticks
        for v in range(int(xmin), int(xmax)+1, 10):
            out.append(f'<text x="{mx(v):.1f}" y="{py+ph+13}" text-anchor="middle" font-size="9.5" fill="#555">{v}%</text>')
        for v in range(int(ymin), int(ymax)+1, 10):
            out.append(f'<text x="{px-5}" y="{my(v)+3.5:.1f}" text-anchor="end" font-size="9.5" fill="#555">{v}%</text>')
        out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+27}" text-anchor="middle" font-size="10" fill="#555">Original test accuracy</text>')
        return "".join(out)

    c10_old = [70, 74, 78, 82, 85, 88, 91, 93, 95, 96]
    im_old = [55, 60, 64, 68, 72, 74, 76, 78, 80, 82]
    body = panel(0, "CIFAR-10 (schematic)", 65, 100, 50, 100, c10_old, 1.32, -37.0)
    body += panel(212, "ImageNet (schematic)", 50, 85, 40, 85, im_old, 1.11, -20.2)
    body += '<text x="11" y="96" transform="rotate(-90 11 96)" text-anchor="middle" font-size="10" fill="#555">New test accuracy</text>'
    save("generalisation/new-test-sets.svg", svg_wrap(420, 198, body))

# ---------------------------------------------------------------------------
# 3. generalisation/random-labels.svg
# ---------------------------------------------------------------------------
def make_random_labels():
    px, py, pw, ph = 52, 24, 344, 152
    def mx(ep): return px + (ep / 20000.0) * pw
    def my(err): return py + ph - (err / 100.0) * ph
    out = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>']
    for e in [0, 25, 50, 75, 100]:
        yy = my(e)
        out.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e5e7eb" stroke-width="0.8"/>')
        out.append(f'<text x="{px-6}" y="{yy+3.5:.1f}" text-anchor="end" font-size="9.5" fill="#555">{e}%</text>')
    for s in [0, 5000, 10000, 15000, 20000]:
        out.append(f'<text x="{mx(s):.1f}" y="{py+ph+14}" text-anchor="middle" font-size="9.5" fill="#555">{s//1000}k</text>')
    true_pts, rand_pts = [], []
    for i in range(41):
        s = i * 500
        # true labels converge fast
        tr = 90.0 * math.exp(-s / 2400.0)
        # random labels plateau briefly then drop to 0
        rn = 90.0 / (1.0 + math.exp((s - 8200.0) / 1400.0))
        true_pts.append((mx(s), my(tr)))
        rand_pts.append((mx(s), my(rn)))
    out.append(polyline(true_pts, "#2563b0", 2.1))
    out.append(polyline(rand_pts, "#c2571a", 2.1))
    out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+30}" text-anchor="middle" font-size="10.5" fill="#555">Training steps (schematic)</text>')
    out.append(f'<text x="15" y="{py+ph/2:.1f}" transform="rotate(-90 15 {py+ph/2:.1f})" text-anchor="middle" font-size="10.5" fill="#555">Training error</text>')
    out.append(
        '<g transform="translate(230, 42)" font-size="10">'
        '<line x1="0" y1="0" x2="18" y2="0" stroke="#2563b0" stroke-width="2.1"/><text x="24" y="3.5">True labels</text>'
        '<line x1="0" y1="16" x2="18" y2="16" stroke="#c2571a" stroke-width="2.1"/><text x="24" y="19.5">Random labels</text>'
        '</g>'
    )
    save("generalisation/random-labels.svg", svg_wrap(420, 214, "".join(out)))

# ---------------------------------------------------------------------------
# 4. generalisation/bias-variance.svg (computed ridge bias-variance!)
# ---------------------------------------------------------------------------
def make_bias_variance():
    # Exact analytical ridge bias^2 + variance curve against ln(lambda)
    # Using spectrum of singular values s_k and true weights w_k
    sv = [3.2, 2.5, 1.9, 1.4, 1.0, 0.72, 0.5, 0.35, 0.24, 0.16]
    tw = [1.0, 0.85, 0.65, 0.45, 0.30, 0.20, 0.12, 0.08, 0.05, 0.03]
    sigma2 = 0.08
    px, py, pw, ph = 52, 22, 344, 152
    lmin, lmax = -3.0, 2.0
    ymax = 0.40
    def mx(lnl): return px + (lnl - lmin) / (lmax - lmin) * pw
    def my(v): return py + ph - (min(v, ymax) / ymax) * ph
    out = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>']
    for v in [0.0, 0.1, 0.2, 0.3, 0.4]:
        yy = my(v)
        out.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e5e7eb" stroke-width="0.8"/>')
        out.append(f'<text x="{px-6}" y="{yy+3.5:.1f}" text-anchor="end" font-size="9.5" fill="#555">{v:.1f}</text>')
    for lnl in [-3, -2, -1, 0, 1, 2]:
        out.append(f'<text x="{mx(lnl):.1f}" y="{py+ph+14}" text-anchor="middle" font-size="9.5" fill="#555">{lnl}</text>')
    b2_pts, var_pts, sum_pts, test_pts = [], [], [], []
    for i in range(61):
        lnl = lmin + (lmax - lmin) * i / 60.0
        lam = math.exp(lnl * 1.4)
        b2 = sum((lam * w / (s*s + lam))**2 for s, w in zip(sv, tw)) * 0.16
        var = sum(sigma2 * s*s / ((s*s + lam)**2) for s in sv) * 0.055
        s_val = b2 + var
        t_val = s_val + 0.055
        b2_pts.append((mx(lnl), my(b2)))
        var_pts.append((mx(lnl), my(var)))
        sum_pts.append((mx(lnl), my(s_val)))
        test_pts.append((mx(lnl), my(t_val)))
    out.append(polyline(b2_pts, "#2563b0", 1.9))
    out.append(polyline(var_pts, "#c2571a", 1.9))
    out.append(polyline(sum_pts, "#7c3aed", 1.8, "5 3"))
    out.append(polyline(test_pts, "#1a1a1a", 2.0))
    out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+30}" text-anchor="middle" font-size="10.5" fill="#555">ln λ (flexibility increases to the left)</text>')
    out.append(f'<text x="15" y="{py+ph/2:.1f}" transform="rotate(-90 15 {py+ph/2:.1f})" text-anchor="middle" font-size="10.5" fill="#555">Error</text>')
    out.append(
        '<g transform="translate(64, 38)" font-size="9.5">'
        '<line x1="0" y1="0" x2="15" y2="0" stroke="#2563b0" stroke-width="2"/><text x="20" y="3.5">Bias²</text>'
        '<line x1="56" y1="0" x2="71" y2="0" stroke="#c2571a" stroke-width="2"/><text x="76" y="3.5">Variance</text>'
        '<line x1="128" y1="0" x2="143" y2="0" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="4 2"/><text x="148" y="3.5">Bias² + Variance</text>'
        '<line x1="230" y1="0" x2="245" y2="0" stroke="#1a1a1a" stroke-width="2"/><text x="250" y="3.5">Test error</text>'
        '</g>'
    )
    save("generalisation/bias-variance.svg", svg_wrap(420, 212, "".join(out)))

# ---------------------------------------------------------------------------
# 5. generalisation/double-descent.svg
# ---------------------------------------------------------------------------
def make_double_descent():
    px, pw = 54, 342
    def mx(x): return px + (x / 100.0) * pw
    # Top panel: test error
    py1, ph1 = 22, 82
    def my1(v): return py1 + ph1 - v * ph1
    # Bottom panel: coefficient norm
    py2, ph2 = 126, 70
    def my2(v): return py2 + ph2 - v * ph2

    err_pts, norm_pts = [], []
    for i in range(101):
        x = i  # x=40 represents N = n (10k features = 10k examples)
        if x < 39:
            err = 0.25 + 0.55 * math.exp(-x / 7.0) + 0.68 * ((x / 39.0)**6)
            nrm = 0.12 + 0.85 * ((x / 39.0)**5)
        elif x == 39 or x == 40:
            err = 0.96
            nrm = 0.96
        else:
            d = (x - 40.0) / 60.0
            err = 0.18 + 0.78 * math.exp(-d * 6.5)
            nrm = 0.28 + 0.68 * math.exp(-d * 5.0)
        err_pts.append((mx(x), my1(err)))
        norm_pts.append((mx(x), my2(nrm)))

    out = [
        f'<rect x="{px}" y="{py1}" width="{pw}" height="{ph1}" fill="#fafbfc" stroke="#d1d5db"/>',
        f'<line x1="{mx(40):.1f}" y1="{py1}" x2="{mx(40):.1f}" y2="{py1+ph1}" stroke="#9ca3af" stroke-dasharray="3 3"/>',
        polyline(err_pts, "#c2571a", 2.0),
        f'<text x="{px+4}" y="{py1+12}" font-size="10" font-weight="600">Test error (log scale, schematic)</text>',
        f'<text x="{mx(40)+4:.1f}" y="{py1+14}" font-size="9" fill="#555">N = n (interpolation)</text>',
        f'<rect x="{px}" y="{py2}" width="{pw}" height="{ph2}" fill="#fafbfc" stroke="#d1d5db"/>',
        f'<line x1="{mx(40):.1f}" y1="{py2}" x2="{mx(40):.1f}" y2="{py2+ph2}" stroke="#9ca3af" stroke-dasharray="3 3"/>',
        polyline(norm_pts, "#2563b0", 2.0),
        f'<text x="{px+4}" y="{py2+12}" font-size="10" font-weight="600">Coefficient norm ||w|| (log scale)</text>',
        f'<text x="{px+pw/2:.1f}" y="{py2+ph2+18}" text-anchor="middle" font-size="10.5" fill="#555">Number of random features N (schematic)</text>',
    ]
    save("generalisation/double-descent.svg", svg_wrap(420, 224, "".join(out)))

# ---------------------------------------------------------------------------
# 6. kernels/random-fourier.svg
# ---------------------------------------------------------------------------
def make_random_fourier():
    body = f'''
    <g transform="translate(24, 18)">
      <rect x="0" y="0" width="150" height="128" fill="#fafbfc" stroke="#d1d5db"/>
      <text x="75" y="146" text-anchor="middle" font-size="10.5" fill="#555">1. Project x onto random ω</text>
      <line x1="16" y1="108" x2="136" y2="22" stroke="#2563b0" stroke-width="1.8"/>
      <text x="128" y="18" font-size="11" fill="#2563b0" font-weight="600">ω</text>
      <circle cx="48" cy="48" r="3.5" fill="#c2571a"/>
      <line x1="48" y1="48" x2="66" y2="72" stroke="#6b7280" stroke-dasharray="3 2"/>
      <circle cx="66" cy="72" r="3" fill="#2563b0"/>
      <circle cx="96" cy="84" r="3.5" fill="#1f7a68"/>
      <line x1="96" y1="84" x2="86" y2="58" stroke="#6b7280" stroke-dasharray="3 2"/>
      <circle cx="86" cy="58" r="3" fill="#2563b0"/>
      <text x="12" y="18" font-size="11" fill="#555">ℝᵈ</text>
    </g>
    <path d="M186 82 L222 82" stroke="#555" stroke-width="1.6" marker-end="url(#arr)"/>
    <text x="204" y="74" text-anchor="middle" font-size="9.5" fill="#555">wrap</text>
    <g transform="translate(236, 18)">
      <rect x="0" y="0" width="150" height="128" fill="#fafbfc" stroke="#d1d5db"/>
      <text x="75" y="146" text-anchor="middle" font-size="10.5" fill="#555">2. Map to unit circle (cos, sin)</text>
      <circle cx="75" cy="64" r="42" fill="none" stroke="#2563b0" stroke-width="1.8"/>
      <line x1="25" y1="64" x2="125" y2="64" stroke="#d1d5db" stroke-width="1"/>
      <line x1="75" y1="14" x2="75" y2="114" stroke="#d1d5db" stroke-width="1"/>
      <circle cx="105" cy="34" r="4" fill="#c2571a"/>
      <circle cx="48" cy="32" r="4" fill="#1f7a68"/>
      <text x="112" y="32" font-size="9.5" fill="#c2571a">φ(x)</text>
      <text x="24" y="28" font-size="9.5" fill="#1f7a68">φ(x')</text>
    </g>
    '''
    save("kernels/random-fourier.svg", svg_wrap(410, 178, body, ARROW_DEFS))

# ---------------------------------------------------------------------------
# 7. kernels/ntk-functions.svg
# ---------------------------------------------------------------------------
def make_ntk_functions():
    rng = random.Random(11)
    px, py, pw, ph = 52, 22, 344, 148
    def mx(a): return px + (a / (2 * math.pi)) * pw
    def my(y): return py + ph/2 - (y / 1.8) * (ph/2)
    out = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>']
    out.append(f'<line x1="{px}" y1="{my(0):.1f}" x2="{px+pw}" y2="{my(0):.1f}" stroke="#e5e7eb"/>')
    anchors = [(0.5, 0.8), (1.8, -0.7), (3.6, 0.9), (5.2, -0.4)]
    def mean_f(a):
        num = sum(math.exp(-((a - ax)**2) / 0.9) * ay for ax, ay in anchors)
        den = sum(math.exp(-((a - ax)**2) / 0.9) for ax, ay in anchors)
        return num / (den + 0.1)
    def std_f(a):
        d = min(abs(a - ax) for ax, _ in anchors)
        return 0.04 + 0.34 * (1 - math.exp(-d * 1.6))

    med, hi, lo = [], [], []
    w50, w1000 = [], []
    for i in range(65):
        a = 2 * math.pi * i / 64.0
        m = mean_f(a)
        s = std_f(a)
        med.append((mx(a), my(m)))
        hi.append((mx(a), my(m + 1.28*s)))
        lo.append((mx(a), my(m - 1.28*s)))
        w50.append((mx(a), my(m + s * math.sin(a * 3.1) * 0.9)))
        w1000.append((mx(a), my(m + s * math.cos(a * 2.4) * 0.55)))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in hi + list(reversed(lo)))
    out.append(f'<polygon points="{poly}" fill="#dbeafe" opacity="0.65"/>')
    out.append(polyline(med, "#2563b0", 2.0))
    out.append(polyline(hi, "#60a5fa", 1.1))
    out.append(polyline(lo, "#60a5fa", 1.1))
    out.append(polyline(w50, "#c2571a", 1.4, "3 2"))
    out.append(polyline(w1000, "#1f7a68", 1.4, "4 2"))
    for ax, ay in anchors:
        out.append(f'<circle cx="{mx(ax):.1f}" cy="{my(ay):.1f}" r="3.8" fill="#1a1a1a"/>')
    out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+22}" text-anchor="middle" font-size="10.5" fill="#555">Angle on unit circle θ (schematic)</text>')
    out.append(f'<text x="16" y="{py+ph/2:.1f}" transform="rotate(-90 16 {py+ph/2:.1f})" text-anchor="middle" font-size="10.5" fill="#555">Network output</text>')
    save("kernels/ntk-functions.svg", svg_wrap(420, 204, "".join(out)))

# ---------------------------------------------------------------------------
# 8. kernels/lazy-scale.svg
# ---------------------------------------------------------------------------
def make_lazy_scale():
    px, py, pw, ph = 52, 22, 344, 148
    def mx(t): return px + t * pw  # log10 alpha from 0 to 3
    def my(v): return py + ph - (v / 100.0) * ph
    out = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>']
    for v in [0, 25, 50, 75, 100]:
        yy = my(v)
        out.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e5e7eb" stroke-width="0.8"/>')
        out.append(f'<text x="{px-6}" y="{yy+3.5:.1f}" text-anchor="end" font-size="9.5" fill="#555">{v}%</text>')
    for i, lbl in enumerate(["10⁰", "10¹", "10²", "10³"]):
        out.append(f'<text x="{mx(i/3.0):.1f}" y="{py+ph+14}" text-anchor="middle" font-size="9.5" fill="#555">{lbl}</text>')
    tr_pts, te_pts, st_pts = [], [], []
    for i in range(41):
        t = i / 40.0
        tr = 98 - 22 / (1 + math.exp(-(t - 0.55) * 9))
        te = 88 - 24 / (1 + math.exp(-(t - 0.52) * 9))
        st = 55 + 44 / (1 + math.exp(-(t - 0.45) * 10))
        tr_pts.append((mx(t), my(tr)))
        te_pts.append((mx(t), my(te)))
        st_pts.append((mx(t), my(st)))
    out.append(polyline(tr_pts, "#2563b0", 2.0))
    out.append(polyline(te_pts, "#c2571a", 2.0))
    out.append(polyline(st_pts, "#1f7a68", 2.0, "5 3"))
    out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+30}" text-anchor="middle" font-size="10.5" fill="#555">Output scale α (schematic)</text>')
    out.append(
        '<g transform="translate(64, 152)" font-size="9.5">'
        '<line x1="0" y1="0" x2="14" y2="0" stroke="#2563b0" stroke-width="2"/><text x="18" y="3.5">Train acc</text>'
        '<line x1="76" y1="0" x2="90" y2="0" stroke="#c2571a" stroke-width="2"/><text x="94" y="3.5">Test acc</text>'
        '<line x1="148" y1="0" x2="162" y2="0" stroke="#1f7a68" stroke-width="2" stroke-dasharray="4 2"/><text x="166" y="3.5">Activation stability</text>'
        '</g>'
    )
    save("kernels/lazy-scale.svg", svg_wrap(420, 212, "".join(out)))

# ---------------------------------------------------------------------------
# 9. kernels/noise-kernel-network.svg
# ---------------------------------------------------------------------------
def make_noise_kernel_network():
    px, py, pw, ph = 52, 22, 344, 148
    def mx(t): return px + t * pw
    def my(a): return py + ph - ((a - 50) / 45.0) * ph
    out = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>']
    for a in [55, 65, 75, 85, 95]:
        yy = my(a)
        out.append(f'<line x1="{px}" y1="{yy:.1f}" x2="{px+pw}" y2="{yy:.1f}" stroke="#e5e7eb" stroke-width="0.8"/>')
        out.append(f'<text x="{px-6}" y="{yy+3.5:.1f}" text-anchor="end" font-size="9.5" fill="#555">{a}%</text>')
    nn, nt, rf, lin = [], [], [], []
    for i in range(41):
        t = i / 40.0
        nn.append((mx(t), my(90 - 15 * (t**1.15))))
        nt.append((mx(t), my(90 - 24 * (t**1.05))))
        rf.append((mx(t), my(89 - 27 * (t**1.0))))
        lin.append((mx(t), my(84 - 30 * (t**0.95))))
    out.append(polyline(nn, "#2563b0", 2.2))
    out.append(polyline(nt, "#c2571a", 1.9))
    out.append(polyline(rf, "#1f7a68", 1.9, "4 2"))
    out.append(polyline(lin, "#6b7280", 1.6, "2 2"))
    out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+22}" text-anchor="middle" font-size="10.5" fill="#555">Noise strength τ (schematic)</text>')
    out.append(f'<text x="16" y="{py+ph/2:.1f}" transform="rotate(-90 16 {py+ph/2:.1f})" text-anchor="middle" font-size="10.5" fill="#555">Test accuracy</text>')
    out.append(
        '<g transform="translate(64, 152)" font-size="9.5">'
        '<line x1="0" y1="0" x2="14" y2="0" stroke="#2563b0" stroke-width="2.2"/><text x="18" y="3.5">NN</text>'
        '<line x1="48" y1="0" x2="62" y2="0" stroke="#c2571a" stroke-width="2"/><text x="66" y="3.5">NT / KRR</text>'
        '<line x1="122" y1="0" x2="136" y2="0" stroke="#1f7a68" stroke-width="2" stroke-dasharray="4 2"/><text x="140" y="3.5">RF</text>'
        '<line x1="168" y1="0" x2="182" y2="0" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="2 2"/><text x="186" y="3.5">Linear</text>'
        '</g>'
    )
    save("kernels/noise-kernel-network.svg", svg_wrap(420, 206, "".join(out)))

# ---------------------------------------------------------------------------
# 10. logistic/bishop-gaussians.svg
# ---------------------------------------------------------------------------
def make_bishop_gaussians():
    body = '''
    <g transform="translate(18, 18)">
      <rect width="176" height="148" fill="#fafbfc" stroke="#d1d5db"/>
      <text x="88" y="168" text-anchor="middle" font-size="10.5" fill="#555">Shared-covariance Gaussians</text>
      <g fill="none" stroke="#c2571a" stroke-width="1.4">
        <ellipse cx="62" cy="92" rx="14" ry="22" transform="rotate(-25 62 92)"/>
        <ellipse cx="62" cy="92" rx="28" ry="40" transform="rotate(-25 62 92)" opacity="0.65"/>
        <ellipse cx="62" cy="92" rx="42" ry="56" transform="rotate(-25 62 92)" opacity="0.35"/>
      </g>
      <g fill="none" stroke="#2563b0" stroke-width="1.4">
        <ellipse cx="116" cy="58" rx="14" ry="22" transform="rotate(-25 116 58)"/>
        <ellipse cx="116" cy="58" rx="28" ry="40" transform="rotate(-25 116 58)" opacity="0.65"/>
        <ellipse cx="116" cy="58" rx="42" ry="56" transform="rotate(-25 116 58)" opacity="0.35"/>
      </g>
      <line x1="22" y1="20" x2="154" y2="132" stroke="#1a1a1a" stroke-width="1.4" stroke-dasharray="5 3"/>
    </g>
    <g transform="translate(222, 18)">
      <rect width="176" height="148" fill="#fafbfc" stroke="#d1d5db"/>
      <text x="88" y="168" text-anchor="middle" font-size="10.5" fill="#555">Posterior σ(wᵀx + w₀)</text>
      <line x1="20" y1="126" x2="156" y2="126" stroke="#9ca3af"/>
      <line x1="20" y1="22" x2="156" y2="22" stroke="#e5e7eb" stroke-dasharray="3 3"/>
      <line x1="88" y1="18" x2="88" y2="128" stroke="#e5e7eb" stroke-dasharray="3 3"/>
      <text x="15" y="26" text-anchor="end" font-size="9.5" fill="#555">1</text>
      <text x="15" y="129" text-anchor="end" font-size="9.5" fill="#555">0</text>
    '''
    pts = []
    for i in range(49):
        t = -6 + 12 * i / 48.0
        sig = 1.0 / (1.0 + math.exp(-t))
        x = 20 + (i / 48.0) * 136
        y = 126 - sig * 104
        pts.append((x, y))
    body += polyline(pts, "#c2571a", 2.2) + '</g>'
    save("logistic/bishop-gaussians.svg", svg_wrap(416, 196, body))

# ---------------------------------------------------------------------------
# 11. logistic/calibration-shapes.svg
# ---------------------------------------------------------------------------
def make_calibration_shapes():
    def panel(x0, title, fn, col):
        px, py, pw, ph = x0 + 28, 22, 108, 102
        def mx(v): return px + v * pw
        def my(v): return py + ph - v * ph
        pts = [(mx(i/30.0), my(fn(i/30.0))) for i in range(31)]
        return (
            f'<text x="{px+pw/2:.1f}" y="14" text-anchor="middle" font-size="10.5" font-weight="600">{title}</text>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>'
            f'<line x1="{mx(0):.1f}" y1="{my(0):.1f}" x2="{mx(1):.1f}" y2="{my(1):.1f}" stroke="#9ca3af" stroke-dasharray="3 3"/>'
            + polyline(pts, col, 2.0)
        )
    body = (
        panel(0, "Uncalibrated", lambda p: 1/(1+math.exp(-7*(p-0.5))), "#c2571a") +
        panel(136, "Platt scaling", lambda p: min(1, max(0, 0.96*p + 0.02 + 0.03*math.sin(2*math.pi*p))), "#2563b0") +
        panel(272, "Isotonic", lambda p: math.floor(p * 6) / 6.0 + 0.08 if p < 0.95 else 0.98, "#1f7a68") +
        '<text x="206" y="144" text-anchor="middle" font-size="10" fill="#555">Predicted probability (schematic reliability curves)</text>'
    )
    save("logistic/calibration-shapes.svg", svg_wrap(416, 156, body))

# ---------------------------------------------------------------------------
# 12. logistic/guo-reliability.svg
# ---------------------------------------------------------------------------
def make_guo_reliability():
    def panel(x0, title, accs):
        px, py, pw, ph = x0 + 36, 22, 154, 132
        def mx(v): return px + v * pw
        def my(v): return py + ph - v * ph
        out = [
            f'<text x="{px+pw/2:.1f}" y="14" text-anchor="middle" font-size="11" font-weight="600">{title}</text>',
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>',
        ]
        bw = pw / len(accs)
        for i, a in enumerate(accs):
            conf = (i + 0.5) / len(accs)
            bx = px + i * bw
            # gap bar
            if conf > a:
                out.append(f'<rect x="{bx+1:.1f}" y="{my(conf):.1f}" width="{bw-2:.1f}" height="{(conf-a)*ph:.1f}" fill="#fee2e2" stroke="#c2571a" stroke-width="0.7"/>')
            out.append(f'<rect x="{bx+1:.1f}" y="{my(a):.1f}" width="{bw-2:.1f}" height="{a*ph:.1f}" fill="#2563b0" opacity="0.85"/>')
        out.append(f'<line x1="{mx(0):.1f}" y1="{my(0):.1f}" x2="{mx(1):.1f}" y2="{my(1):.1f}" stroke="#1a1a1a" stroke-dasharray="4 3"/>')
        out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+16}" text-anchor="middle" font-size="9.5" fill="#555">Confidence</text>')
        return "".join(out)
    body = panel(0, "LeNet-5 (schematic)", [0.06, 0.16, 0.27, 0.37, 0.48, 0.57, 0.67, 0.76, 0.85, 0.93])
    body += panel(208, "ResNet-110 (schematic)", [0.05, 0.12, 0.18, 0.24, 0.31, 0.38, 0.47, 0.58, 0.68, 0.78])
    body += '<text x="12" y="88" transform="rotate(-90 12 88)" text-anchor="middle" font-size="9.5" fill="#555">Accuracy</text>'
    save("logistic/guo-reliability.svg", svg_wrap(416, 180, body))

# ---------------------------------------------------------------------------
# 13. logistic/mle-phase.svg
# ---------------------------------------------------------------------------
def make_mle_phase():
    px, py, pw, ph = 52, 22, 344, 148
    def mx(k): return px + (k / 0.6) * pw
    def my(g): return py + ph - (g / 10.0) * ph
    out = [f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>']
    curve = []
    for i in range(41):
        g = 10.0 * i / 40.0
        # Exact boundary starts at kappa=0.5 for gamma=0 and decreases monotonically
        k = 0.5 / (1.0 + 0.18 * g + 0.045 * g * g)
        curve.append((mx(k), my(g)))
    poly = f"{px},{py+ph} " + " ".join(f"{x:.1f},{y:.1f}" for x, y in curve) + f" {px},{py}"
    out.append(f'<polygon points="{poly}" fill="#dbeafe" opacity="0.7"/>')
    out.append(polyline(curve, "#2563b0", 2.2))
    out.append(f'<text x="{mx(0.14):.1f}" y="{my(2.2):.1f}" font-size="10.5" font-weight="600" fill="#1e40af">MLE exists</text>')
    out.append(f'<text x="{mx(0.36):.1f}" y="{my(6.2):.1f}" font-size="10.5" font-weight="600" fill="#c2571a">Separable (no finite MLE)</text>')
    for k in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]:
        out.append(f'<text x="{mx(k):.1f}" y="{py+ph+14}" text-anchor="middle" font-size="9.5" fill="#555">{k:.1f}</text>')
    out.append(f'<text x="{px+pw/2:.1f}" y="{py+ph+30}" text-anchor="middle" font-size="10.5" fill="#555">Ratio κ = d / B (schematic)</text>')
    out.append(f'<text x="15" y="{py+ph/2:.1f}" transform="rotate(-90 15 {py+ph/2:.1f})" text-anchor="middle" font-size="10.5" fill="#555">Signal strength γ</text>')
    save("logistic/mle-phase.svg", svg_wrap(420, 212, "".join(out)))

# ---------------------------------------------------------------------------
# 14. logistic/sur-candes-bias.svg
# ---------------------------------------------------------------------------
def make_sur_candes_bias():
    rng = random.Random(19)
    # Top: fitted vs true weights (slope ~ 1.499)
    px, py1, pw, ph1 = 52, 20, 344, 86
    def mx1(w): return px + (w + 1.0) / 2.0 * pw
    def my1(w): return py1 + ph1 - (w + 1.8) / 3.6 * ph1
    out = [
        f'<rect x="{px}" y="{py1}" width="{pw}" height="{ph1}" fill="#fafbfc" stroke="#d1d5db"/>',
        f'<line x1="{mx1(-1):.1f}" y1="{my1(-1):.1f}" x2="{mx1(1):.1f}" y2="{my1(1):.1f}" stroke="#1a1a1a" stroke-dasharray="3 3"/>',
        f'<line x1="{mx1(-1):.1f}" y1="{my1(-1.499):.1f}" x2="{mx1(1):.1f}" y2="{my1(1.499):.1f}" stroke="#c2571a" stroke-width="1.8"/>',
        f'<text x="{px+6}" y="{py1+14}" font-size="10" font-weight="600">Fitted vs true weight (slope α ≈ 1.499)</text>',
    ]
    for _ in range(42):
        w = rng.uniform(-0.9, 0.9)
        wh = 1.499 * w + rng.gauss(0, 0.22)
        wh = max(-1.7, min(1.7, wh))
        out.append(f'<circle cx="{mx1(w):.1f}" cy="{my1(wh):.1f}" r="2.2" fill="#2563b0" opacity="0.65"/>')
    # Bottom: predicted vs true probabilities
    py2, ph2 = 128, 76
    def mx2(p): return px + p * pw
    def my2(p): return py2 + ph2 - p * ph2
    out.append(f'<rect x="{px}" y="{py2}" width="{pw}" height="{ph2}" fill="#fafbfc" stroke="#d1d5db"/>')
    out.append(f'<line x1="{mx2(0):.1f}" y1="{my2(0):.1f}" x2="{mx2(1):.1f}" y2="{my2(1):.1f}" stroke="#1a1a1a" stroke-width="1.4"/>')
    out.append(f'<text x="{px+6}" y="{py2+14}" font-size="10" font-weight="600">Fitted probabilities crowd near 0 and 1</text>')
    for _ in range(48):
        p = rng.uniform(0.05, 0.95)
        logit = math.log(p / (1 - p))
        phat = 1 / (1 + math.exp(-(1.5 * logit + rng.gauss(0, 0.85))))
        out.append(f'<circle cx="{mx2(p):.1f}" cy="{my2(phat):.1f}" r="2.1" fill="#c2571a" opacity="0.6"/>')
    out.append(f'<text x="{px+pw/2:.1f}" y="{py2+ph2+18}" text-anchor="middle" font-size="10" fill="#555">True probability (schematic)</text>')
    save("logistic/sur-candes-bias.svg", svg_wrap(420, 232, "".join(out)))

# ---------------------------------------------------------------------------
# 15. logistic/ng-jordan.svg
# ---------------------------------------------------------------------------
def make_ng_jordan():
    def panel(x0, y0, title, nb_fn, lr_fn):
        px, py, pw, ph = x0 + 34, y0 + 20, 160, 74
        def mx(t): return px + t * pw
        def my(e): return py + ph - e * ph
        nb = [(mx(i/20.0), my(nb_fn(i/20.0))) for i in range(21)]
        lr = [(mx(i/20.0), my(lr_fn(i/20.0))) for i in range(21)]
        return (
            f'<text x="{px+pw/2:.1f}" y="{y0+13}" text-anchor="middle" font-size="10" font-weight="600">{title}</text>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>'
            + polyline(nb, "#2563b0", 1.8)
            + polyline(lr, "#c2571a", 1.8, "4 2")
        )
    body = (
        panel(0, 4, "Crossing regime A", lambda t: 0.42 + 0.35*math.exp(-t*5), lambda t: 0.25 + 0.65*math.exp(-t*3.2)) +
        panel(210, 4, "Crossing regime B", lambda t: 0.38 + 0.30*math.exp(-t*6), lambda t: 0.22 + 0.58*math.exp(-t*3.0)) +
        panel(0, 108, "Liver disorders (LR leads)", lambda t: 0.48 + 0.16*math.exp(-t*4), lambda t: 0.30 + 0.28*math.exp(-t*4.5)) +
        panel(210, 108, "Promoters (NB leads)", lambda t: 0.20 + 0.45*math.exp(-t*5), lambda t: 0.36 + 0.45*math.exp(-t*3.5)) +
        '<g transform="translate(108, 222)" font-size="9.5">'
        '<line x1="0" y1="0" x2="18" y2="0" stroke="#2563b0" stroke-width="2"/><text x="23" y="3.5">Naive Bayes (solid)</text>'
        '<line x1="128" y1="0" x2="146" y2="0" stroke="#c2571a" stroke-width="2" stroke-dasharray="4 2"/><text x="151" y="3.5">Logistic (dashed)</text>'
        '</g>'
    )
    save("logistic/ng-jordan.svg", svg_wrap(416, 234, body))

# ---------------------------------------------------------------------------
# 16. softmax/sampled-softmax-bias.svg
# ---------------------------------------------------------------------------
def make_sampled_softmax_bias():
    def panel(x0, title, u0, s0):
        px, py, pw, ph = x0 + 28, 22, 108, 102
        def mx(t): return px + t * pw
        def my(l): return py + ph - l * ph
        uni = [(mx(i/20.0), my(u0 + 0.35*math.exp(-i/5.0))) for i in range(21)]
        sof = [(mx(i/20.0), my(s0 + 0.48*math.exp(-i/5.0))) for i in range(21)]
        ker = [(mx(i/20.0), my(s0 + 0.02 + 0.46*math.exp(-i/5.0))) for i in range(21)]
        return (
            f'<text x="{px+pw/2:.1f}" y="14" text-anchor="middle" font-size="10" font-weight="600">{title}</text>'
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#fafbfc" stroke="#d1d5db"/>'
            + polyline(uni, "#c2571a", 1.8)
            + polyline(sof, "#2563b0", 1.8)
            + polyline(ker, "#1f7a68", 1.6, "4 2")
        )
    body = (
        panel(0, "Dataset A", 0.56, 0.14) +
        panel(136, "Dataset B", 0.58, 0.16) +
        panel(272, "Dataset C", 0.52, 0.18) +
        '<g transform="translate(86, 142)" font-size="9.5">'
        '<line x1="0" y1="0" x2="14" y2="0" stroke="#c2571a" stroke-width="2"/><text x="18" y="3.5">Uniform</text>'
        '<line x1="68" y1="0" x2="82" y2="0" stroke="#2563b0" stroke-width="2"/><text x="86" y="3.5">Softmax</text>'
        '<line x1="138" y1="0" x2="152" y2="0" stroke="#1f7a68" stroke-width="2" stroke-dasharray="4 2"/><text x="156" y="3.5">Kernel</text>'
        '</g>'
    )
    save("softmax/sampled-softmax-bias.svg", svg_wrap(416, 156, body))

# ---------------------------------------------------------------------------
# 17. softmax/unargmaxable.svg
# ---------------------------------------------------------------------------
def make_unargmaxable():
    body = '''
    <g transform="translate(20, 18)">
      <rect width="176" height="148" fill="#fafbfc" stroke="#d1d5db"/>
      <polygon points="88,24 28,126 148,126" fill="#dbeafe" opacity="0.55" stroke="#2563b0" stroke-width="1.5"/>
      <circle cx="88" cy="24" r="4.5" fill="#2563b0"/><text x="88" y="15" text-anchor="middle" font-size="10">w₁</text>
      <circle cx="28" cy="126" r="4.5" fill="#1f7a68"/><text x="20" y="139" font-size="10">w₂</text>
      <circle cx="148" cy="126" r="4.5" fill="#7c3aed"/><text x="148" y="139" text-anchor="middle" font-size="10">w₃</text>
      <circle cx="88" cy="92" r="4.5" fill="#c2571a"/><text x="88" y="108" text-anchor="middle" font-size="10" fill="#c2571a" font-weight="600">w₄ (inside)</text>
      <text x="88" y="166" text-anchor="middle" font-size="10" fill="#555">Class 4 lies inside convex hull</text>
    </g>
    <g transform="translate(220, 18)">
      <rect width="176" height="148" fill="#fafbfc" stroke="#d1d5db"/>
      <text x="88" y="166" text-anchor="middle" font-size="10" fill="#555">Max probability per class</text>
      <rect x="26" y="34" width="24" height="96" fill="#2563b0"/><text x="38" y="142" text-anchor="middle" font-size="9.5">1</text>
      <rect x="62" y="34" width="24" height="96" fill="#1f7a68"/><text x="74" y="142" text-anchor="middle" font-size="9.5">2</text>
      <rect x="98" y="34" width="24" height="96" fill="#7c3aed"/><text x="110" y="142" text-anchor="middle" font-size="9.5">3</text>
      <rect x="134" y="108" width="24" height="22" fill="#c2571a"/><text x="146" y="142" text-anchor="middle" font-size="9.5">4</text>
      <text x="146" y="102" text-anchor="middle" font-size="8.5" fill="#c2571a">&lt; 0.25</text>
    </g>
    '''
    save("softmax/unargmaxable.svg", svg_wrap(416, 196, body))

# ---------------------------------------------------------------------------
# 18. softmax/relu-regions.svg
# ---------------------------------------------------------------------------
def make_relu_regions():
    body = '''
    <g transform="translate(68, 14)">
      <rect width="280" height="180" fill="#fafbfc" stroke="#1a1a1a" stroke-width="1.2"/>
      <polygon points="0,0 112,0 92,68 0,54" fill="#dbeafe" stroke="#555" stroke-width="0.9"/>
      <polygon points="112,0 220,0 174,58 92,68" fill="#fef3c7" stroke="#555" stroke-width="0.9"/>
      <polygon points="220,0 280,0 280,82 174,58" fill="#d1fae5" stroke="#555" stroke-width="0.9"/>
      <polygon points="0,54 92,68 78,128 0,136" fill="#fce7f3" stroke="#555" stroke-width="0.9"/>
      <polygon points="92,68 174,58 188,120 78,128" fill="#e0e7ff" stroke="#555" stroke-width="0.9"/>
      <polygon points="174,58 280,82 280,144 188,120" fill="#fee2e2" stroke="#555" stroke-width="0.9"/>
      <polygon points="0,136 78,128 118,180 0,180" fill="#f3e8ff" stroke="#555" stroke-width="0.9"/>
      <polygon points="78,128 188,120 212,180 118,180" fill="#ccfbf1" stroke="#555" stroke-width="0.9"/>
      <polygon points="188,120 280,144 280,180 212,180" fill="#ffedd5" stroke="#555" stroke-width="0.9"/>
      <text x="140" y="198" text-anchor="middle" font-size="10" fill="#555">Affine polytopes (outer regions extend to ∞)</text>
    </g>
    '''
    save("softmax/relu-regions.svg", svg_wrap(416, 224, body))

# ---------------------------------------------------------------------------
# 19. softmax/label-smoothing.svg
# ---------------------------------------------------------------------------
def make_label_smoothing():
    rng = random.Random(23)
    def panel(x0, title, spread):
        cx, cy = x0 + 96, 98
        verts = [(cx, cy-58), (cx-54, cy+38), (cx+54, cy+38)]
        cols = ["#2563b0", "#c2571a", "#1f7a68"]
        out = [
            f'<rect x="{x0+12}" y="18" width="168" height="148" fill="#fafbfc" stroke="#d1d5db"/>',
            f'<text x="{x0+96}" y="182" text-anchor="middle" font-size="10.5" fill="#555">{title}</text>',
        ]
        for (vx, vy), c in zip(verts, cols):
            for _ in range(18):
                px = vx + rng.gauss(0, spread)
                py = vy + rng.gauss(0, spread)
                out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="{c}" opacity="0.78"/>')
        return "".join(out)
    body = panel(8, "Without label smoothing", 14.0) + panel(212, "With label smoothing", 4.5)
    save("softmax/label-smoothing.svg", svg_wrap(416, 196, body))

# ---------------------------------------------------------------------------
# 20. softmax/neural-collapse.svg
# ---------------------------------------------------------------------------
def make_neural_collapse():
    rng = random.Random(31)
    stages = [("Epoch 2", 18.0), ("Epoch 16", 11.0), ("Epoch 65", 5.5), ("Epoch 350", 1.8)]
    out = []
    for idx, (label, spread) in enumerate(stages):
        col = idx % 2
        row = idx // 2
        x0, y0 = 16 + col * 198, 12 + row * 108
        cx, cy = x0 + 88, y0 + 50
        verts = [(cx, cy-30), (cx-30, cy+22), (cx+30, cy+22)]
        cols = ["#2563b0", "#c2571a", "#1f7a68"]
        out.append(f'<rect x="{x0}" y="{y0}" width="182" height="90" fill="#fafbfc" stroke="#d1d5db"/>')
        out.append(f'<text x="{x0+8}" y="{y0+15}" font-size="9.5" font-weight="600">{label}</text>')
        for (vx, vy), c in zip(verts, cols):
            out.append(f'<line x1="{cx}" y1="{cy}" x2="{vx}" y2="{vy}" stroke="{c}" stroke-width="1" stroke-dasharray="2 2" opacity="0.5"/>')
            for _ in range(12):
                px = vx + rng.gauss(0, spread)
                py = vy + rng.gauss(0, spread)
                out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.0" fill="{c}" opacity="0.72"/>')
            out.append(f'<circle cx="{vx}" cy="{vy}" r="3.6" fill="#fff" stroke="{c}" stroke-width="1.5"/>')
    save("softmax/neural-collapse.svg", svg_wrap(416, 232, "".join(out)))

if __name__ == "__main__":
    make_holdout_reuse()
    make_new_test_sets()
    make_random_labels()
    make_bias_variance()
    make_double_descent()
    make_random_fourier()
    make_ntk_functions()
    make_lazy_scale()
    make_noise_kernel_network()
    make_bishop_gaussians()
    make_calibration_shapes()
    make_guo_reliability()
    make_mle_phase()
    make_sur_candes_bias()
    make_ng_jordan()
    make_sampled_softmax_bias()
    make_unargmaxable()
    make_relu_regions()
    make_label_smoothing()
    make_neural_collapse()
