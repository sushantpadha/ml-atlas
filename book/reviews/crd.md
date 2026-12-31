PASS. Rebuilt the opening, so that the missing premise and the same-input question come before any formula, and added the section `student`. It derives L(h) <= L(h*) <= I(T;S) - log K, the exact shortfall E_Q[(r+K) log(1+r/K)] and its floor of 1 nat, which are ours beyond Eqs. 8 to 18 of the paper. Checked them on a random joint table and on the idealised dataset. Corrected h at cosine 0.8 to 0.99989. The paper's N is our K, and the reading r = M exp(u/tau) is ours. Table 1 and the ablation match the PDF. Two differences from the printed method, the first-batch normaliser and the averaged bank rows, were read from `crd/memory.py` in the authors' RepDistiller repository.

Sources opened: Tian et al. (arXiv 1910.10699) pp. 3-5, Eqs. 4-7, 10, 18-19; p. 6 Table 1; negatives ablation (N from 16 to 16384). CLIP-KD (arXiv 2307.12732) section 3.2.1.

Figure: `posterior.svg`, optimal critic against P/Q for K=1 and 16. Our own SVG, computed or drawn by `checks/crd.py --figures`. No third-party artwork, so no third-party licence applies.

Final edit: unslop and technical-writing passes done.

Checks: `checks/crd.py` verifies the pointwise maximiser numerically, the worked critic values and the bank sample.

Source figure: `fig1a-compression.webp`, Figure 1a, from https://arxiv.org/abs/1910.10699. Licence: CC BY-NC-SA 4.0.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Batch C): replaced CC BY-NC-SA 4.0 `fig1a-compression.webp` with original schematic SVG `fig1a-compression.svg` after Tian et al. (2020), Figure 1a. No third-party artwork remains.
