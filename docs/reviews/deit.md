DRAFTED (needs review): Tier standard, heavy form.

Sources opened: Touvron et al. (arXiv 2012.12877) pp. 6-8, Eqs. 2-3, Figure 2; p. 10 Table 3; teacher choice (RegNetY-16GF).

Figure: `two-paths.svg`, redrawn after DeiT Figure 2 with a label-teacher disagreement. Our own SVG, computed or drawn by `checks/deit.py --figures`. No third-party artwork, so no third-party licence applies.

Final edit: unslop and technical-writing passes done.

Checks: `checks/deit.py` verifies the worked logits, the one-half optimum of a single head and which parameters each loss reaches.

Double-check:

- The single-head identity is exact without label smoothing; the paper smooths the true label with 0.1.
- Table 3 values were read from extracted text.
