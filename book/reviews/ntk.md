PASS: Tier standard. Split from `kernels`, whose section on tangent kernels Opus had checked. The introduction, the history, the solved two-layer example and one exercise are new. Opus checked them, rederived the new mathematics, and its findings on overstated claims, missing conditions and terse passages were addressed.

The two-layer linear network is the warmup model of Lewkowycz et al. (2020), section 2.1. The gradient-flow solution (4) follows from their update equations; we have not found it stated in this form and do not claim it as new.

`checks/ntk.py` checks (4) and (5) by integrating gradient flow, the quoted kernel values and the exercise with rescaled weights.

Not opened: Neal 1996 (through Bishop 6.4.7). The proofs of Allen-Zhu-Li, Lee, Shankar and Fort are unread.

Figures, in `public/figures/kernels/`: `ntk-functions.webp` (https://arxiv.org/pdf/1806.07572), `lazy-scale.webp` (https://arxiv.org/pdf/1812.07956) and `noise-kernel-network.webp` (https://arxiv.org/pdf/2006.13409), all under the arXiv non-exclusive distribution licence.

Strict review (issue #9, 2026-12-30): meets the bar, unchanged. Rederived (3) to (5), the conserved quantity, the three quoted final kernels and the exercise with rescaled weights.

- Figure provenance (#5): replaced `kernels/ntk-functions.webp`, `kernels/lazy-scale.webp`, and `kernels/noise-kernel-network.webp` with original schematic SVGs.
