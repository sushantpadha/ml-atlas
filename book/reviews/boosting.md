PASS. Every remaining claim has an opened source or a line in `checks/boosting.py`, apart from the minor items under Unverified.

Checked: all numbers and the figure paths (script); Hastie et al. sections 10.1 to 10.6, 10.10 to 10.12, 15.3.4 and the chapter 10 bibliographic notes in the extracted text; Chen and Guestrin arXiv v3, sections 1, 2 and 3.4.

Fixed: the algorithm omitted the initial best constant and the per-leaf refit; "every round lowers the training error" now states loss and step conditions; the linear-learner and 900-outlier answers were overstated; "practical champion on tables" removed; "pseudo-responses" replaced by the sourced "pseudo-residuals".

Added claims: history (Schapire 1990, AdaBoost, Friedman-Hastie-Tibshirani 2000, Mason et al.), the training-error identity, loss table, absolute-loss and log-loss worked rounds, XGBoost split score, AdaBoost reweighting, tree size and interaction order, subsampling, quantile-loss question.

Unverified (minor): Friedman 2001 was not reopened: the URL in `book/sources.json` returns a 404 page, so its statements are cited through Hastie et al. Schapire, Freund and Schapire, Friedman-Hastie-Tibshirani and Mason are also cited through Hastie et al. Bishop section 14.3 is carried over from the draft. The curves come from one simulated training set. `npm run check` and the browser check were not run.

Where to look: the log-loss round and the second-order paragraph in section `slope`.

Strict review for issue #9 (2026-12-30): read in full against STYLE.md. No claims changed.
