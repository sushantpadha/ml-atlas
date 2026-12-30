PASS

Checked against the extracted text of Wang et al. (sections 2, 3, tables 1, 2, figure 5, conclusion) and Brown et al. (sections 1, 2, 4.1). The vote curves and figure paths are recomputed by checks/self-consistency.py.

Fixed:

- 1/sqrt(n) error does not imply early saturation on one question. Replaced by the statement about wide and close gaps.
- Greedy decoding does not return the likeliest path, only the locally likeliest tokens.
- 41% on MATH is the best of voting and reward-model selection, on 128 problems, not the vote alone.
- Raw-probability weighting did much worse than counting. Length-normalised weighting matched it.

Added claims in the rewrite: earlier reranking methods (Wang et al., sections 1 and 4), the gains of 3 to 24 points on arithmetic tasks (table 2), and a Hoeffding plus union bound on the failure probability, checked against the exact values in the script.

Unverified (minor): the advice on reading the count of distinct answers is our reasoning. Browser layout of the figure.

Where to look: the Brown paragraph in section share.

Strict review (issue #9, 2026-12-30): replaced a hidden answer that repeated the body by one on normalisation.
