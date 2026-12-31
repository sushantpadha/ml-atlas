PASS: Tier standard. Split from `kernels`, whose section on approximation Opus had checked. The introduction, the error bounds (2) and (4), the variants and the exercises are new. Opus checked them, rederived the new mathematics, and its findings on overstated claims, missing conditions and terse passages were addressed.

`checks/kernel-approximation.py` checks the random-feature error and its variance, formula (3), the Nystrom projection, its trace bound and the change in the ridge coefficients.

Bounds (2) and (4) are standard linear algebra and are not claimed as ours.

Figure: `public/figures/kernels/random-fourier.webp`, https://people.eecs.berkeley.edu/~brecht/papers/07.rah.rec.nips.pdf, licence unknown.

Strict review (issue #9, 2026-12-30): meets the bar, unchanged. Rederived bounds (2) and (4) and the exponent n^(-1/4) for one kernel value.

- Figure provenance (#5): replaced `kernels/random-fourier.webp` with an original schematic SVG.
