PASS. Every claim is supported, or listed below as minor and unverified.

Checked: the variance, sample-variance, duplicated-row and Hoeffding derivations and the loss bound rederived; numbers run by `checks/monte-carlo.py` (passes); Owen's history, theorems 2.1 and 2.2, section 2.8, 3/n bound and antithetic pairs; Cauchy averages (Grinstead and Snell p. 303); TinyCLIP table 1 and temperature; Recht et al. set size and accuracy drop; both figures.

Fixed: the rare-loss alt text now describes the two equal tallest bars; the unmeasured correlation between the two models' errors is weakened to non-independence; the 83% to 72% result is scoped to the models Recht et al. tested; the last hidden answer now answers its question.

Added claims: none.

Voice: the chapter already meets `docs/style/writing.md`, so there is no rewrite commit.

Unverified (minor): Owen's history is secondary; TinyCLIP's per-row correlation and the temperature used in its runs are not measured or checked against code; figures were not viewed in the app at 390 px.

Note: the body is far shorter than the `full` tier in `src/graph.ts`. The source pack records that the owner asked for a short page.

Where to look: the appendices of `book/chapters/monte-carlo.mdx`.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.

Figure audit (#5, 2026-12-31): 2 referenced `.webp` figure(s) unresolved (licence unchecked; replace or verify permission); 2 missing caption link (`<a href=...>` or Markdown `[text](url)`) in `<figcaption>`. See `docs/figure-audit.md`.

Figure audit update (#5, Batch 3): replaced `monte-carlo/row-coverage.webp` and `monte-carlo/rare-loss.webp` with original computed `row-coverage.svg` and `rare-loss.svg` (`checks/figures_part0_batch3.py`).
