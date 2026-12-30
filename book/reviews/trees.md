PASS. Every remaining claim has an opened source or a line in `checks/trees.py`, apart from the minor items under Unverified.

Checked: all numbers (script); Hastie et al. sections 9.2, 9.5, 15.2 and 15.3.4 in the extracted text; Grinsztajn et al. arXiv v1, sections 1, 5 and A.2.2.

Fixed: the random forest description omitted feature subsampling; unit invariance now states the exception for new points between training values; Grinsztajn's 50000-row trend added; "try boosted trees" weakened to a baseline.

Added claims: history (Morgan and Sonquist, CART, C4.5), gain identity, running-sum cost, cost-complexity pruning with the winds' breakpoints, Gini as one-hot squared error, the (400, 400) split example, depth table, bagging variance, categorical and missing values.

Unverified (minor): Morgan and Sonquist 1963, Breiman et al. 1984, Quinlan and Jordan and Jacobs 1994 are cited through Hastie et al., not opened. Bishop section 14.4 is carried over from the draft's reading. `npm run check` and the browser check were not run.

Where to look: the pruning paragraphs in section `greedy`, and the three findings in section `modern`.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
