PASS. Checked SCAN section 4, Table 2 and Figure 5 and CLIP Table 1. Retained the stated tie convention and avoided inferring a 5K smoothing setting. Random R@1 is equal across directions within each split. That fact alone does not explain the measured gap.

Sources opened: SCAN (arXiv 1803.08024) pp. 9-12: section 4, Tables 1-2. CLIP p. 7 Table 1.

Figures: `gallery.svg` is ours, computed by `checks/metrics.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/metrics.py` verifies both directions and the random-ranking formula by enumeration. `npm run check` passes.

Source figures added:
- `scan-fig5-captions.webp`: Figure 5 column (c), Lee et al., https://arxiv.org/pdf/1803.08024. Licence: arXiv non-exclusive distribution licence 1.0, not an open licence. Cropped, reproduced with credit. The photograph is from Flickr30K, whose own terms the paper does not state.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure provenance (issue #5, Part 4 batch 2, 2026-12-31): Replaced `metrics/scan-fig5-captions.webp` with original schematic SVG (`metrics/scan-fig5-captions.svg`); old `.webp` moved to Trash.
