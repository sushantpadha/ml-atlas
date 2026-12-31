PASS: Tier full. Written by Sonnet from `book/packs/kernels.md`, checked by Opus.

Opus confirmed the theorem and derivations. Its findings on sources and flow were addressed: the 2001 paper's own claims, Boser's cleaned test set, the variance formula's credit, the assumptions behind the uniform, Rudi-Rosasco and tangent-kernel results, how the Ghorbani models were trained, and the order of the PCA and Yang-Hu passages.

`checks/kernels.py` checks the feature counts, the small examples (shortcut, three-item table, XOR, five points, one-norm), Gaussian process deviations, the logistic coefficients, KPCA centring, the rate examples and the margin bound.

After the owner's reading, the introduction and history were rewritten for continuity, the titles became technical, and the parts on approximation and tangent kernels became the chapters `kernel-approximation` and `ntk`. The mathematics is unchanged.

Only the abstract of Argyriou et al. was read. Not opened or verified: Aronszajn 1950, Kimeldorf-Wahba 1970, Poggio, Neal, Schmitt, Cox-O'Sullivan, Rasmussen-Williams. Mercer's proof and the proofs of Allen-Zhu-Li, Lee, Shankar, Fort, Belkin and Yang et al. are unread. Plot readings are approximate.

Figures (`public/figures/kernels/`):

- `kernel-pca.webp`: https://www.mlpack.org/papers/kpca.pdf, licence unknown.

Strict review (issue #9, 2026-12-30): meets the bar. Recomputed the three-item table, both ridge examples, the indefinite case and the closure rules by hand. The only change is one symbol: the polynomial degree was p in the text and q in the table, and is now p.

Figure audit (#5, 2026-12-31): 5 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 1 unreferenced `.webp` file(s) in `public/figures/kernels/` (`ntk-embeddings.webp`). See `docs/figure-audit.md`.

Figure replacement (#5, 2026-12-31): Replaced the referenced `kernel-pca.webp` with a numpy-computed own-work SVG (`kernel-pca.svg`) using the exact RBF kernel $\exp(-\|x-x'\|^2/0.1)$ on three synthetic clusters. Caption updated to credit own work after Schölkopf, Smola and Müller. All numerical claims in prose preserved.
