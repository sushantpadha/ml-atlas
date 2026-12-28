DRAFTED (needs review): Tier full (graph tier), light form.

Sources opened: SCAN (arXiv 1803.08024) pp. 9-12: section 4, Tables 1-2. CLIP p. 7 Table 1.

Figures: `gallery.svg` is ours, computed by `checks/metrics.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/metrics.py` verifies both directions and the random-ranking formula by enumeration. `npm run check` passes. No browser pass.

Double-check:
- The 1,000 vs 5,000 table uses SCAN i-t LSE (Table 2). The 1K row lists lambda2=20; the 5K row does not restate it.
- Smaller-index tie breaking is our convention.
