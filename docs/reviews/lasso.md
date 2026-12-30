PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/lasso.py`, apart from the minor items under Unverified. Tier standard.

Checked: Tibshirani 1996 sections 1, 2.2, 2.3, 5, 7 and 10; Elements of Statistical Learning sections 3.4.2 to 3.4.4, 3.8.5 and 3.8.6 and Table 3.3; Bishop section 3.1.4; Zou and Hastie 2005 sections 1 and 2.3; Zhao and Yu 2006 section 2; Beck and Teboulle 2009 (total variation paper) section III; Templeton et al. loss and limitations; Gao et al. section 5.1. `python3 checks/lasso.py` passed.

Fixed: copies split freely only into parts of one sign; the dictionary penalty is weighted by decoder length; removed "near copies compete for the same role"; weakened the claim that hardware must remove whole rows or columns.

Added claims: optimality theorem with proof and uniqueness corollaries; proximal gradient derivation; overlapping, near-copy and irrepresentable examples (computed); O(1/k) and O(1/k^2) rates; simulation and prostate evidence; history of precedents; elastic net, refitting and TopK.

Unverified: Tibshirani's scan loses its displayed formulas, so the soft threshold rests on the chapter's derivation. The 2Bd operation count is ours. Frank and Friedman, Donoho and Johnstone and Breiman are cited only through Tibshirani.

Not run: `npm run check` and the browser check (build excluded from this task).

Where to look: the figure labels changed to "Disc" and "Diamond"; the new table in `evidence`; new section ids `optimality`, `compute`, `evidence`, `limits`.

Strict review for issue #9 (2026-12-30): read in full. The hidden questions now have their own "Check yourself" section. No claims changed.
