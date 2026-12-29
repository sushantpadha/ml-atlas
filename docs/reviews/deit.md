DRAFTED (needs review): Tier standard, heavy form.

Sources opened: Touvron et al. (arXiv 2012.12877) pp. 6-8, Eqs. 2-3, Figure 2; p. 10 Table 3; teacher choice (RegNetY-16GF).

Source figure: `fig2-token.webp`, Figure 2, from https://arxiv.org/abs/2012.12877. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Final edit: unslop and technical-writing passes done.

Checks: `checks/deit.py` verifies the worked logits, the one-half optimum of a single head and which parameters each loss reaches.

Double-check:

- The single-head identity is exact without label smoothing; the paper smooths the true label with 0.1.
- Table 3 values were read from extracted text.
