DRAFTED (needs review): Tier full.

Sources opened: cocoapi `coco.py` createIndex (BSD-style). torchvision v0.22.0 `flickr.py` (BSD-3-Clause). SCAN (arXiv 1803.08024) section 4.1.

Figure: `relevance.svg` is ours with every cell blank, drawn by `checks/data.py`. No third-party material.

Final edit: unslop and technical-writing passes done.

Checks: `checks/data.py` checks the fixture's properties and the COCO split sum. The Dataset is not implemented.

Double-check:

- The fail-at-construction policy is our choice.
- "A smaller gallery has fewer competitors" is our reasoning, not SCAN's.
- COCO annotation field `caption` is not shown in the cited lines.

The blank worksheet is original and uses no third-party artwork or licence.
