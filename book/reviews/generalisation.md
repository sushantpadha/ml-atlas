PASS. Tier full.

Checked: Zhang et al. table 1, ImageNet figures and Theorem 1; Recht et al. drops, fit and table 2; Shalev-Shwartz and Ben-David statements 4.5, 4.6, 11.2, 13.2, 13.9, 26.5; Hastie et al. theorem 1; ESL 7.10 and 7.12; Blum and Hardt figure 1 and theorem 3.1; Bousquet and Elisseeff theorem 12; Nagarajan and Kolter; Dziugaite and Roy table 1; Dwork et al. holdout experiment; Roelofs et al. All numeric tables run in `checks/generalisation.py`.

Fixed: removed "a small change in how pictures were picked cost more than a decade of reuse" and the claim that classical counting says a memorising network cannot generalise. Added the conditions of the least squares formula.

Added: the chapter grew from about 1,100 words to the full tier, written from the pack. New sections `reuse`, `classes`, `stability`, `decomposition`, `limits`, `check` and three appendices. Three source figures.

Unverified (minor): statements read only from the pack (Vapnik and Chervonenkis history, Valiant, Feldman and Vondrak, Hardt-Recht-Singer, Dwork STOC, Hardt-Ullman, Steinke-Ullman, Mania, Negrea, Neal, Yang, PAC-Bayes and no free lunch theorems). The one-pass training remark has no source. The McDiarmid and Sauer proofs are sketches. Figure licences unchecked.

Where to look: `reuse` (the counting bound (4) is assembled from Blum and Hardt and Dwork et al.), `appendix-sauer`, the three figures at 390 px (no browser check, no build).

Strict review for issue #9 (2026-12-30): second read of the whole chapter. Rederived (1) to (8), the least squares identity, the Rademacher, stability and Sauer proofs, and the values in the tables. No error found. The three figures (Dwork, Recht, Zhang) come from papers under the arXiv non-exclusive licence.

Figure audit (#5, 2026-12-31): 5 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 1 unreferenced `.webp` file(s) in `public/figures/generalisation/` (`network-variance.webp`). See `docs/figure-audit.md`.

- Figure provenance (#5): replaced `holdout-reuse.webp`, `new-test-sets.webp`, and `random-labels.webp` with original schematic SVGs.
