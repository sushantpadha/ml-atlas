PASS. Every claim is supported, or listed below as minor and unverified.

Checked: both theorems and the proposition rederived; every number run by `checks/sampling.py` (passes); history and definition 4.5 (Grinstead and Snell pp. 17-19, 152), i.i.d. assumption (SSBD section 2.1), ancestral sampling (Bishop 8.1.2), Blitzstein and Hwang theorems 1.4.7, 1.4.8, 3.9.3, 5.3.1, Ross 10.3, Murphy 4.7.3 and 8.4.1, LAION-400M filters and count, TinyCLIP supplement settings, training-code sampling paths, both figures.

Fixed: the abstract now says a dataset operation can change the one-draw law, not that it always does; the minibatch practice claim now cites Murphy 8.4.1.

Added claims: none.

Voice: the chapter already meets `docs/style/writing.md`, so there is no rewrite commit.

Unverified (minor): the history rests on a textbook account; how TinyCLIP's combined run split and drew its 2:1 batches is unpublished, and the chapter says so; the figures were not viewed in the app at 390 px.

Where to look: the TinyCLIP section of `book/chapters/sampling.mdx`.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.

Figure audit (#5, 2026-12-31): 2 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 2 missing caption link (`<a href=...>` or Markdown `[text](url)`) in `<figcaption>`. See `docs/figure-audit.md`.

Figure audit update (#5, Batch 1): replaced `sampling/inverse-cdf.webp` with original schematic `inverse-cdf.svg` (`checks/figures_part0.py`).

Figure audit update (#5, Batch 3): replaced `sampling/batch-laws.webp` with original computed `batch-laws.svg` (`checks/figures_part0_batch3.py`).
