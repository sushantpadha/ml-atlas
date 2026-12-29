# Checks the fixture's stated properties, the split arithmetic and the blank grid.
# It does not implement the Dataset or fill in relevance.
import sys
from pathlib import Path

images = [{"id": 17, "file_name": "a.png"}, {"id": 42, "file_name": "b.png"}]
annotations = [
    {"id": 903, "image_id": 42, "caption": "a dog runs"},
    {"id": 101, "image_id": 17, "caption": "a dog runs"},
    {"id": 555, "image_id": 42, "caption": "two benches under a tree"},
]
assert len({i["id"] for i in images}) == 2 and len({a["id"] for a in annotations}) == 3
assert len({a["caption"] for a in annotations}) < len(annotations)
assert [a["id"] for a in annotations] != sorted(a["id"] for a in annotations)
# SCAN section 4.1: the COCO pieces add up to the stated 123,287 images.
assert 82783 + 5000 + 5000 + 30504 == 123287

parts = []
for column, caption in enumerate(["caption 903", "caption 101", "caption 555"]):
    parts.append(f'<text x="{130 + 80 * column}" y="24" text-anchor="middle">{caption}</text>')
for row, image in enumerate(images):
    parts.append(f'<text x="80" y="{66 + 60 * row}" text-anchor="end">image {image["id"]}</text>')
    for column in range(3):
        parts.append(f'<rect x="{90 + 80 * column}" y="{32 + 60 * row}" width="80" height="60" fill="none" stroke="#555"/>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 164" font-family="sans-serif" font-size="13" '
       f'fill="#1a1a1a"><rect width="340" height="164" fill="#fff"/>{"".join(parts)}</svg>\n')
path = Path("public/figures/data/relevance.svg")
if "--figures" in sys.argv:
    path.write_text(svg)
assert path.read_text() == svg, f"rerun with --figures: {path}"
# A held-out pair whose image has four other captions, 10% held out independently.
assert round(1 - 0.1**4, 4) == 0.9999
# Recall at K averaged over folds is never below recall on the full gallery.
import torch

torch.manual_seed(0)
sims = torch.randn(50, 50) + 2 * torch.eye(50)
recall = lambda s, k: (s.topk(k, 1).indices == torch.arange(len(s))[:, None]).any(1).double().mean()
for k in (1, 5):
    folds = torch.stack([recall(sims[i:i + 10, i:i + 10], k) for i in range(0, 50, 10)]).mean()
    assert folds >= recall(sims, k)
print("data ok")
