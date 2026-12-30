---
title: "Statistical bias and variance"
part: 0
tier: standard
status: planned
map-parent: variance
question: "Why can a noisy estimator be accurate on average yet unreliable?"
essence: "The bias of an estimator is the gap between its expected value and the quantity it estimates, and its variance measures its spread around that expected value. When the second moment is finite, the mean squared error is the squared bias plus the variance, so a biased estimator can have a smaller error than an unbiased one."
graph-edges:
  needs: [expectation, variance]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Estimators as random variables
- bias: Bias and variance of an estimator
- decomposition: Decomposition of the mean squared error (main result)
- shrinkage: A biased estimator with a smaller error
- limits: What the mean squared error does not show

## Left to other chapters

- variance: variance of sums and the sample variance
- mle: the information bound and the bias of the fitted variance
- bias-variance-tradeoff: the test error of a fitted predictor with noise
- monte-carlo: the error of an average over draws
