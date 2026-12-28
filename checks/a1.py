# Draws the blank audit table only. It does not implement A1.
import sys
from pathlib import Path

parts = []
columns = [(10, 60, "class ID"), (70, 80, "name"), (150, 130, "prompt"), (280, 70, "column")]
for x, width, title in columns:
    for row in range(5):
        parts.append(f'<rect x="{x}" y="{10 + 34 * row}" width="{width}" height="34" fill="{"#eee" if row == 0 else "none"}" stroke="#555"/>')
    parts.append(f'<text x="{x + width / 2:.0f}" y="31" text-anchor="middle">{title}</text>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 190" font-family="sans-serif" font-size="13" '
       f'fill="#1a1a1a"><rect width="360" height="190" fill="#fff"/>{"".join(parts)}</svg>\n')
path = Path("public/figures/a1/audit.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
print("a1 ok")
