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
# Exchanging two class names on a balanced 100-class test set moves accuracy by at most 2 points.
import torch

torch.manual_seed(0)
labels = torch.arange(100).repeat_interleave(100)
scores = torch.randn(10_000, 100)
scores[torch.arange(10_000), labels] += 3
order = torch.arange(100)
order[[3, 7]] = order[[7, 3]]
right = scores.argmax(1) == labels
exchanged = scores[:, order].argmax(1) == labels
assert set(labels[right != exchanged].tolist()) <= {3, 7}
assert 0 < (right.double().mean() - exchanged.double().mean()).abs() <= 0.02
print("a1 ok")
