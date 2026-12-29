DRAFTED (needs review): Tier standard.

Sources opened: Agarwal et al., https://arxiv.org/pdf/2306.13649, pp. 2-4 (contributions, section 3.1, Eqs. 2-4, Algorithm 1) and p. 6 (ablations). Read from the PDF.

Figure: `visited.svg` is ours, computed by `checks/on-policy.py`. Original artwork, no third-party licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/on-policy.py` verifies the three KL terms, the logit gradients and the split of the exact derivative into kept and omitted terms. `npm run check` passes. No browser pass.

Double-check:

- The 2.1, 1.7 and 1.9 times figures are relative to baseline distillation's gains, averaged over student sizes.
- The explanation of what the dropped term would reward is our derivation, not a claim of the paper.
- Algorithm 1 flips the coin once per batch. The objective is its expectation.

Source figure: `minillm-fig3.webp`, Gu et al., MiniLLM, Figure 3, panels stacked, from https://arxiv.org/abs/2306.08543. Licence: arXiv non-exclusive distribution licence 1.0 (no reuse licence granted to third parties; embedded with attribution).
