---
title: "Kernel regression, Nadaraya-Watson"
part: 1
tier: full
status: reviewed
tour: true
map-parent: kernels
question: "How can nearby training targets predict a new target?"
essence: "Kernel regression predicts the target at a query as the average of the stored targets, each weighted by a nonnegative function of its closeness, which is the least squares fit of one constant around the query. Only the width of the weighting function is fitted, and the number of examples needed grows exponentially with the input dimension."
graph-edges:
  needs: [expectation]
  coveredBy: [attention]
research:
  pack: false
  sources: [bishop, pooling, esl, coverhart, beyer99]
---

## Topics

- ask: Estimating a value from nearby measurements
- history: Local averages before attention
- why: The locally weighted mean (main result)
- width: The choice of bandwidth
- edges: Error at the edges and local linear regression
- attention: Relation to attention
- space: High dimensions and computational cost

## Appendix

- appendix-rate: bias and variance for small widths

## Left to other chapters

- attention: the same average with learned queries, keys and values
- nearest-neighbours: a fixed number of equal voters
- kernels: kernels that are inner products
- metric-learning: learning the distance
- bias-variance-tradeoff: splitting error into bias and variance
- linear-attention: avoiding the score of every pair
