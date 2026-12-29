import math
import sys
from pathlib import Path

# ImageNet top-1 from TinyCLIP Tables 2, 3 and 6; control listed first.
panels = [
    ("Loss: ViT-40M/32, inherited, 1 epoch", [("contrastive", 53.4), ("affinity", 55.5)]),
    ("Start: 50% compression, distilled, 1 epoch", [("none", 37.8), ("manual", 54.0), ("automatic", 54.9)]),
    ("Schedule: to 25% size, 2 epochs total", [("one stage", 47.0), ("two stages", 49.0)]),
]
gains = [[round(v - rows[0][1], 1) for _, v in rows[1:]] for _, rows in panels]
assert gains == [[2.1], [16.2, 17.1], [2.0]]
assert (63 + 31, 45 + 18) == (94, 63)


def top(delta, scale, batch):
    odds = math.exp(delta * scale)
    return odds / (odds + batch - 1)


assert round(top(0.1, 50, 1024), 3) == 0.127
assert round(top(0.1, 50, 32768), 4) == 0.0045
# Figure 7 of the supplement: the reported sweep peaks at 50.
sweep = dict(zip([30, 40, 50, 60, 80, 100, 120, 140], [55.0, 55.4, 55.5, 55.2, 54.2, 54.0, 54.2, 54.0]))
assert max(sweep, key=sweep.get) == 50

parts, y = [], 0
for title, rows in panels:
    parts.append(f'<text x="8" y="{y + 20}" font-weight="bold">{title}</text>')
    y += 30
    for index, (name, value) in enumerate(rows):
        colour = "#8a8a8a" if index == 0 else "#2563b0"
        width = value * 3.6
        parts.append(f'<text x="92" y="{y + 15}" text-anchor="end">{name}</text>')
        parts.append(f'<rect x="100" y="{y}" width="{width:.1f}" height="20" fill="{colour}"/>')
        parts.append(f'<text x="{104 + width:.1f}" y="{y + 15}">{value:.1f}</text>')
        y += 26
    y += 16
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {y}" font-family="sans-serif" '
       f'font-size="13" fill="#1a1a1a"><rect width="360" height="{y}" fill="#fff"/>{"".join(parts)}</svg>\n')
path = Path("public/figures/paper/comparisons.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
assert 49408 * 512 == 25_296_896  # token table excluded from the counts
assert round(54.9 - 54.0, 1) == 0.9 and round(55.5 - 54.0, 1) == 1.5
print("paper ok")
