import sys
from math import log10
from pathlib import Path


def block_counts(n, d, f):
    weights = 4 * d * d + 2 * d * f
    attention_projections = n * 4 * d * d
    mlp_projections = n * 2 * d * f
    products = 2 * n * n * d
    return weights, attention_projections, mlp_projections, products


weights, attention, mlp, products = block_counts(77, 512, 2048)
assert (weights, 4 * 512**2, 2 * 512 * 2048) == (3145728, 1048576, 2097152)
assert (attention, mlp, products) == (80740352, 161480704, 6071296)
assert 4 * 512**2 / weights == 1 / 3

# Crossovers at d=512, f=4d.
assert block_counts(1024, 512, 2048)[3] == block_counts(1024, 512, 2048)[1]
assert block_counts(2048, 512, 2048)[3] == block_counts(2048, 512, 2048)[2]
assert block_counts(3072, 512, 2048)[3] == sum(block_counts(3072, 512, 2048)[1:3])
# Attention as a whole (projections and products) passes the MLP at N=2d.
_, a, m, p = block_counts(1024, 512, 2048)
assert a + p == m

# The ledger against ViT-B/32 in OpenCLIP: 12 blocks per tower.
vision_blocks = 12 * block_counts(50, 768, 3072)[0]
text_blocks = 12 * block_counts(77, 512, 2048)[0]
assert (vision_blocks, text_blocks) == (84934656, 37748736)
vision_norms_biases = 12 * (4 * 768 + 3072 + 768 + 4 * 768)
patch, positions, proj = 32 * 32 * 3 * 768, 50 * 768 + 768, 768 * 512
vision = vision_blocks + vision_norms_biases + patch + positions + proj + 2 * 2 * 768
text_norms_biases = 12 * (4 * 512 + 2048 + 512 + 4 * 512)
table = 49408 * 512
text_without_table = text_blocks + text_norms_biases + 77 * 512 + 2 * 512 + 512 * 512
assert (vision, text_without_table, table) == (87849216, 38131200, 25296896)
assert round((vision + text_without_table + table + 1) / 1e6, 1) == 151.3


def macs(n, d, f):
    _, a, m, p = block_counts(n, d, f)
    return a + m + p


vision_macs = 12 * macs(50, 768, 3072) + 49 * patch
text_macs = 12 * macs(77, 512, 2048)
assert (round(vision_macs / 1e9, 2), round(text_macs / 1e9, 2)) == (4.41, 2.98)
assert round((vision_macs + text_macs) / 1e9, 1) == 7.4
share = 2 * 50**2 * 768 / macs(50, 768, 3072)
assert round(100 * share, 1) == 1.1

# Halve the heads at fixed head width: projections and products both halve, and the projections supply nearly all of the saving.
_, a, _, p = block_counts(50, 768, 3072)
assert a / (a + p) > 0.96

# Figure: MACs per block for one sequence against its length.
X = lambda n: 50 + 290 * (log10(n) - log10(64)) / (log10(16384) - log10(64))
Y = lambda v: 250 - 210 * (log10(v) - 6) / 6
ns = [64 * 2 ** (k / 4) for k in range(33)]


def line(values, colour, dash=""):
    points = " ".join(f"{X(n):.1f},{Y(v):.1f}" for n, v in zip(ns, values))
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{points}" fill="none" stroke="{colour}" stroke-width="2"{extra}/>'


rows = [block_counts(n, 512, 2048) for n in ns]
body = f'<path d="M50 250H345M50 250V30" stroke="#888" fill="none"/>'
body += line([r[1] for r in rows], "#2563b0")
body += line([r[2] for r in rows], "#1a1a1a")
body += line([r[3] for r in rows], "#b45309")
body += line([r[1] + r[2] for r in rows], "#777", "5 4")
for n, label in ((1024, "1024"), (2048, "2048"), (3072, "3072")):
    value = 2 * n * n * 512
    body += f'<circle cx="{X(n):.1f}" cy="{Y(value):.1f}" r="3.5" fill="#b45309"/>'
for n in (64, 256, 1024, 4096, 16384):
    body += f'<text x="{X(n):.1f}" y="266" text-anchor="middle">{n}</text>'
for exponent in range(6, 13):
    body += f'<text x="44" y="{Y(10**exponent) + 4:.1f}" text-anchor="end">1e{exponent}</text>'
body += '<text x="8" y="18">MACs per block</text>'
body += '<text x="195" y="286" text-anchor="middle">Tokens N</text>'
for i, (colour, label) in enumerate(
    (("#777", "all projections (dashed)"), ("#1a1a1a", "MLP"),
     ("#2563b0", "attention projections"), ("#b45309", "score and value products"))
):
    body += f'<text x="62" y="{42 + 17 * i}" fill="{colour}">{label}</text>'
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 295" font-family="sans-serif" '
       f'font-size="13" fill="#1a1a1a"><rect width="360" height="295" fill="#fff"/>{body}</svg>\n')
path = Path("public/figures/redundancy/macs.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("redundancy ok")

# Grouped-query attention with 8 query heads and 2 key-value heads, in units of d squared.
assert 2 + 2 * 2 / 8 == 2.5
