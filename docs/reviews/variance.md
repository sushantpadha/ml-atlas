DRAFTED (needs verification): graph tier `full`.

Steps 1 and 3 of `docs/briefs/write.md`. The light style review (step 2) was not run.

Written from `.sources/packs/variance.md`. No source was reopened on 2026-12-30; page numbers are the pack's PDF pages.

Checks run: `checks/variance.py` passed (every table, the toy batch, total variance, Chebyshev example, float32 cancellation).

Checks not run: `npm run check`, `npm run browser`. Reuse rights for the two Blitzstein and Hwang figures are not established.

Proved in the chapter: variance of a sum, equicorrelated mean, finite population correction, Chebyshev, total variance, sample variance expectation, running update.

Not verified:

- Fisher 1918, Bienayme and Chebyshev originals were not opened.
- TinyCLIP batch sizes are taken from the `sampling` pack.
- The remark that fast-decaying correlations keep order 1/B is standard, unproved and uncited.
- No measurement of row-loss correlation in TinyCLIP exists in anything read.
