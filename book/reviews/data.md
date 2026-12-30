PASS. Checked the COCO index builder, the torchvision Flickr30k loader and the splits in SCAN section 4.1. The policy of failing at construction is our choice and the text says so. Derived the leak of a pair-level split and the direction in which a smaller gallery moves recall. The Dataset stays unsolved.

Sources opened: cocoapi `coco.py` createIndex (BSD-style). torchvision v0.22.0 `flickr.py` (BSD-3-Clause). SCAN (arXiv 1803.08024) section 4.1.

Figure: `relevance.svg` is ours with every cell blank, drawn by `checks/data.py`. No third-party material.

Final edit: unslop and technical-writing passes done.

Checks: `checks/data.py` checks the fixture's properties and the COCO split sum. The Dataset is not implemented.

The blank worksheet is original and uses no third-party artwork or licence.
