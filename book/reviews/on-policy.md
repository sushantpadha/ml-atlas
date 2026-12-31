PASS. Recomputed the three divergences, their logit gradients and the split of the coupled derivative, and compared Eqs. 2 to 4, Algorithm 1, the page 2 gains and the page 6 ablations with the PDF. The sampling section now separates the gradient of L with the sampling parameters held fixed, which the update follows exactly, from that of the coupled objective. Added a compounding estimate and the reason why a poor initial student defeats the method. The account of what the dropped term rewards is ours. Algorithm 1 draws its coin once per batch, and the objective is the expectation.

Sources opened: Agarwal et al., https://arxiv.org/pdf/2306.13649, pp. 2-4 (contributions, section 3.1, Eqs. 2-4, Algorithm 1) and p. 6 (ablations). Read from the PDF.

Figure: `visited.svg` is ours, computed by `checks/on-policy.py`. Original artwork, no third-party licence.

Checks: `checks/on-policy.py` verifies the three KL terms, the logit gradients and the split of the exact derivative into kept and omitted terms. `npm run check` passes. The browser checks passed at 390 and 1440 px in both themes.

Source figure: `minillm-fig3.webp`, Gu et al., MiniLLM, Figure 3, panels stacked, from https://arxiv.org/abs/2306.08543. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the imitation-learning origin (Ross et al., 2011) and scheduled sampling (Bengio et al., 2015). The abstracts of both were read, and the comparison with Ross et al. is on page 4 of the GKD paper. Status moved from done to reviewed, because the sign-off covered the old text.

First reading pass (2026-12-31). Checked the expert labels on states visited by the learner against the DAgger algorithm in Ross et al. (2011), p. 4, and the choice of previous token against the training procedure in Bengio et al. (2015).

Figure permissions update (issue #5, Part 5): replaced `minillm-fig3.webp` -> `minillm-fig3.svg` (Original schematic adapted from Gu et al. (2023), MiniLLM Figure 3.) No third-party artwork remains for these figures.
