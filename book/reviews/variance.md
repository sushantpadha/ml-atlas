PASS: every remaining claim is supported or listed below as minor and unverified.

Checked (2026-12-30): Grinstead and Snell (PDF pp. 314, 318), Blitzstein and Hwang (PDF pp. 189, 347-348, 449-452), Durrett (PDF pp. 64-65), Charlesworth and Edwards, Hastie et al. (PDF p. 607), Bouthillier et al. (PDF pp. 6-7), TinyCLIP supplement Table 8; theorems, tables and answers rederived; `checks/variance.py` passes.

Fixed: the condition for sigma^2/B in the abstract; the fast-decay remark, now a stated bound with proof and check; dependence of row losses; scope of the equicorrelated model; bias of s; figure caption said "accuracy" for a segmentation panel.

Removed: "The standard deviation is an older notion"; "Most wrong error bars ..." (no source).

Added claims: Var of the mean <= sigma^2 (1+2R)/B under summable correlation bounds (proved in text, checked numerically).

Unverified (minor): Fisher 1918 and the Bienayme and Chebyshev originals; no measurement of TinyCLIP row-loss correlation exists in anything read; reuse rights for the two Blitzstein and Hwang figures.

Not run: `npm run check`, browser.

Where to look: "Correlated and finite-population averages".

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.

Figure audit (#5, 2026-12-31): 4 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission). See `docs/figure-audit.md`.

Figure audit update (#5, Batch 2): replaced `variance/grinstead-die-averages.webp` with original exact-convolution plot `grinstead-die-averages.svg` (`checks/figures_part0.py`).

Figure audit update (#5, Batch 3): replaced `variance/blitzstein-correlation.webp` (deterministic 4-panel scatter plot) and `variance/blitzstein-within-between.webp` (illustrative 3-cluster variance decomposition) with original scripted SVGs (`checks/figures_part0.py`).

Figure audit update (#5, Batch 4): verified exact primary arXiv license for `variance/bouthillier-standard-error.webp` (`https://arxiv.org/abs/2103.03098`, CC BY 4.0); kept with attribution and license in caption.
