import sys
from pathlib import Path
from statistics import mean, stdev

# Synthetic numbers that illustrate the arithmetic. Nothing was trained.
runs = {
    "top1": ([40.0, 41.2, 39.1], [39.4, 40.9, 38.2]),
    "r1_i2t": ([30.0, 31.5, 29.2], [31.2, 32.3, 30.6]),
    "minutes": ([100, 102, 98], [121, 125, 118]),
}


def paired(a, b):
    d = [y - x for x, y in zip(a, b)]
    return d, mean(d), stdev(d) if len(d) > 1 else None


expected = {"top1": ([-0.6, -0.3, -0.9], -0.6, 0.3), "r1_i2t": ([1.2, 0.8, 1.4], 1.13, 0.31), "minutes": ([21, 23, 20], 21.33, 1.53)}
for name, (a, b) in runs.items():
    d, m, s = paired(a, b)
    assert ([round(x, 1) for x in d], round(m, 2), round(s, 2)) == expected[name], name
assert paired([1.0], [2.0])[2] is None

# Paper values, Table 1: TinyCLIP ViT-61M/32 against OpenCLIP ViT-B/32 (LAION-400M).
tiny, base = (62.1, 78.6, 63.3, 53.9, 35.9), (62.9, 79.3, 62.0, 53.3, 35.4)
assert [round(t - b, 1) for t, b in zip(tiny, base)] == [-0.8, -0.7, 1.3, 0.6, 0.5]

# Figure: an empty quality against latency plot.
body = '<path d="M50 210H340M50 210V30" stroke="#555" fill="none"/>'
body += '<text x="10" y="18">Held-out quality, higher is better</text>'
body += '<text x="195" y="232" text-anchor="middle">Warmed latency, lower is better</text>'
body += '<circle cx="72" cy="48" r="7" fill="none" stroke="#2563b0" stroke-width="2.5"/>'
body += '<path d="M130 95L86 60" stroke="#2563b0" stroke-width="2" fill="none"/><path d="M82 57l12 2l-7 8z" fill="#2563b0"/>'
body += '<text x="135" y="105">preferred corner</text>'
body += '<text x="195" y="150" text-anchor="middle" fill="#555">plot one point per run ID</text>'
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 240" font-family="sans-serif" '
       f'font-size="13" fill="#1a1a1a"><rect width="360" height="240" fill="#fff"/>{body}</svg>\n')
path = Path("public/figures/results/tradeoff.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
# Pairing: the variance identity, the unpaired SD and the t interval with two degrees of freedom.
a, b = runs["top1"][0], runs["top1"][1]
cov = sum((x - mean(a)) * (y - mean(b)) for x, y in zip(a, b)) / 2
assert abs(stdev(a) ** 2 + stdev(b) ** 2 - 2 * cov - paired(a, b)[2] ** 2) < 1e-9
assert (round(stdev(a), 2), round(stdev(b), 2)) == (1.05, 1.35)
assert round((stdev(a) ** 2 + stdev(b) ** 2) ** 0.5, 2) == 1.71
t2 = 0.95 * (2 / (1 - 0.95**2)) ** 0.5  # exact 97.5% quantile for two degrees of freedom
assert round(t2, 2) == 4.30
assert [round(t2 * paired(*runs[k])[2] / 3**0.5, 2) for k in ("top1", "r1_i2t")] == [0.75, 0.76]
# Break-even query counts.
saved = 1 / 2452 - 1 / 3191
assert round(saved * 1000, 3) == 0.094 and round(86400 / saved / 1e8, 1) == 9.1
assert round(7200 / (0.010 - 0.010 / 1.3) / 1e6, 1) == 3.1
print("results ok")
