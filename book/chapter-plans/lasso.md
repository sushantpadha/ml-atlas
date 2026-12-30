---
title: "Lasso regression"
part: 1
tier: standard
status: reviewed
map-parent: linear
question: "How can a linear model set some coefficients exactly to zero?"
essence: "Add the absolute coefficient norm to the fit loss."
graph-edges:
  needs: [linear]
  coveredBy: [linear]
  tradesOff:
    - { to: ridge, why: "An L1 penalty produces exact zero weights for feature selection at the cost of a non-smooth objective.", source: lasso }
research:
  pack: false
  sources: [lasso, esl, bishop, zouhastie, zhaoyu, beckteboulle, monosemantic, gaosae]
---

## Topics

- useless: Why ridge keeps every feature
- corner: Soft thresholding
- optimality: Optimality conditions
- compute: Computing the solution
- read: Reading the selected features
- evidence: Prediction error against ridge and subset selection
- sparse: Sparse codes and sparse weights
- limits: Limits and questions

## Old plan, to trim

Show when an absolute penalty removes a coefficient. Magnitude removes weights after fitting.
