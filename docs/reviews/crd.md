DRAFTED (needs review): Tier standard, heavy form.

Sources opened: Tian et al. (arXiv 1910.10699) pp. 3-5, Eqs. 4-7, 10, 18-19; p. 6 Table 1; negatives ablation (N from 16 to 16384). CLIP-KD (arXiv 2307.12732) section 3.2.1.

Figure: `posterior.svg`, optimal critic against P/Q for K=1 and 16. Our own SVG, computed or drawn by `checks/crd.py --figures`. No third-party artwork, so no third-party licence applies.

Final edit: unslop and technical-writing passes done.

Checks: `checks/crd.py` verifies the pointwise maximiser numerically, the worked critic values and the bank sample.

Double-check:

- The chapter's K is the paper's N, and its u/tau critic uses a score letter of ours.
- The reading r = M exp(u/tau) and the idealised r = M case are our derivation.
- The mutual information bound was cut as a tangent.

Source figure: `fig1a-compression.webp`, Figure 1a, from https://arxiv.org/abs/1910.10699. Licence: CC BY-NC-SA 4.0.
