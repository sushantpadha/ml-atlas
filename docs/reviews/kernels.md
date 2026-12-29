PASS: Tier full. Written by Sonnet from `.sources/packs/kernels.md`, checked by Opus.

Opus confirmed the theorem and derivations. Its findings on sources and flow were addressed: the 2001 paper's own claims, Boser's cleaned test set, the variance formula's credit, the assumptions behind the uniform, Rudi-Rosasco and tangent-kernel results, how the Ghorbani models were trained, and the order of the PCA and Yang-Hu passages.

`checks/kernels.py` checks the feature counts, the small examples (shortcut, three-item table, XOR, five points, one-norm), Gaussian process deviations, the logistic coefficients, formula (13) and its variance by simulation, KPCA centring, the rate examples, the margin bound and formula (14) against gradient flow.

Only the abstract of Argyriou et al. was read. Not opened or verified: Aronszajn 1950, Kimeldorf-Wahba 1970, Poggio, Neal, Schmitt, Cox-O'Sullivan, Rasmussen-Williams. Mercer's proof and the proofs of Allen-Zhu-Li, Lee, Shankar, Fort, Belkin and Yang et al. are unread. Plot readings are approximate.

Figures (`public/figures/kernels/`):

- `kernel-pca.webp`: https://www.mlpack.org/papers/kpca.pdf, licence unknown.
- `random-fourier.webp`: https://people.eecs.berkeley.edu/~brecht/papers/07.rah.rec.nips.pdf, licence unknown.
- `ntk-functions.webp`: https://arxiv.org/pdf/1806.07572, arXiv non-exclusive distribution licence.
- `lazy-scale.webp`: https://arxiv.org/pdf/1812.07956, arXiv non-exclusive distribution licence.
- `noise-kernel-network.webp`: https://arxiv.org/pdf/2006.13409, arXiv non-exclusive distribution licence.
