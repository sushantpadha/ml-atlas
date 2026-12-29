DRAFTED (needs review): Tier standard.

Sources opened: Hsieh et al., https://arxiv.org/pdf/2305.02301, pp. 3-5 (section 3, Eqs. 1-4) and p. 9 (Eq. 5, Tables 1 and 2). Read from the PDF.

Figure: `graphs.svg` is ours, computed by `checks/traces.py`. Original artwork, no third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/traces.py` verifies the worked arithmetic, the token counts and the Table 2 differences. `npm run check` passes. No browser pass.

Double-check:

- The 30 and 2 token counts are assumed.
- The Jesse's room problem is the paper's example on page 2. The wrong step 11+15=26 is invented.
- The answer-and-steps audit is our proposal. The paper does not run it.
- Table 2 does not say whether finetuning uses human labels. Section 3.2 allows either.

Source figure: `fig2-two-tasks.webp`, Figure 2, lower half, rearranged, from https://arxiv.org/abs/2305.02301. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).
