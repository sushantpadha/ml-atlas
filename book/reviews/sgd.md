PASS. Every remaining claim is supported by a source page read in this review or by `checks/sgd.py`, or is listed below as minor and unverified.

Checked: the equations and proofs (rederived), the numbers (`checks/sgd.py`), and the cited passages of Bottou-Curtis-Nocedal, Goyal, Shallue, McCandlish, Robbins-Monro, SGDR, Keskar, Dinh, Zhang, Mishchenko, Kidambi, Sutskever, Lessard, Smith, Bottou-Bousquet, Shalev-Shwartz theorem 14.8 and Murphy.

Fixed: the O(1/epsilon) batch-growth result is theorem 5.3 (not theorem 5.1 and corollary 5.2), now with its conditions; the lower bound is in section 4.4; Murphy schedules are section 8.4.3; Kidambi's counterexample is section 3; Goyal rows above 8192 used gradual warmup; Zhang's noise measurements are at initialisation; the scope of Shallue's out-of-sample study and the optimiser behind the ResNet-8 numbers; the Polyak-Juditsky optimal constant holds only in some cases; the heavy-ball figure caption; smaller variance without replacement needs B > 1.

Added claims: heavy-ball pseudocode in buffer form (same recurrence as the text, not run); the normalised-buffer answer in Check yourself; abstract scope.

Unverified (minor): originals of perceptron, LMS, Polyak 1964, Nesterov 1983 and Polyak-Juditsky; SVRG and SAGA rest on Bottou-Curtis-Nocedal and Murphy. No build or `npm run check` was run.

Figures are crops from source PDFs. Apart from Shallue et al. (CC BY 4.0), no open reuse licence was seen, so they are for private review.

Where to look: sections `batch-size`, `evidence`, `limits`.

Strict review for issue #9 (2026-12-30): read in full. The CC BY 4.0 licence of the Shallue et al. figure holds for the JMLR version, which the caption now links. The arXiv copy has a non-exclusive licence only. The Bottou, Goyal, McCandlish and Lessard figures are arXiv non-exclusive.

Figure audit (#5, 2026-12-31): 6 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 5 missing caption link (`<a href=...>` or Markdown `[text](url)`) in `<figcaption>`. See `docs/figure-audit.md`.
