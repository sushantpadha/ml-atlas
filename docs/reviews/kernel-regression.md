PASS: every remaining claim is supported by an opened source, derived in the chapter or computed in `checks/kernel-regression.py`, apart from the minor items under Unverified. Tier full.

Checked: Bishop sections 2.5.1 and 6.3.1; Hastie, Tibshirani and Friedman sections 2.5 and 6.1 to 6.3; Dive into Deep Learning section 10.1; Cover and Hart, introduction; Beyer et al. 1999, abstract and introduction; the figure table and code. `python3 checks/kernel-regression.py` passed.

Fixed: in many dimensions the weights become even only when the width grows with the typical distance, and with a fixed width a few examples take almost all the weight (the old text said they are always nearly even); dot-product and Gaussian weights agree for equal key lengths only at the matching scale; the Dive into Deep Learning section is 10.1, not 11.2; the fixed-distance limitation is one of the classical method only.

Added claims: history, minimiser proof, linear smoother properties, density derivation, narrow and wide limits, leave-one-out identity, bias, variance and rate with an appendix, boundary bias, local linear regression, dimension rates. Numbers are in the check script.

Unverified: Nadaraya 1964, Watson 1964 and Fix and Hodges 1951 are cited through Bishop and Cover and Hart. Beyer's theorem was read as a statement, not its proof. The appendix derivation is heuristic about the ratio of random sums. The travel times and soundings are invented or simulated. The body is about 2,500 words, short of the full tier's 6,000; the rest of the subject belongs to the kernels, attention and bias-variance chapters.

Not run: `npm run check` and the browser check (build excluded from this task).

Where to look: the new `history`, `edges` and `appendix-rate` sections; MDX rendering of the figure and table.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
