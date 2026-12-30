---
title: "Variance"
part: 0
tier: full
status: published
tour: true
map-parent: expectation
question: "How do we measure typical squared spread around an average?"
essence: "The variance of a random variable with a finite second moment is its expected squared distance from its mean. The variance of a sum is the sum of all pairwise covariances, so an average of B uncorrelated terms of equal variance has that variance divided by B, and correlated terms need not."
graph-edges:
  needs: [expectation]
research:
  pack: true
  sources: [durrett-probability, grinstead-snell, blitzstein-hwang, esl, bouthillier21, charlesworth18, tiny]
---

## Topics

- history: Two laws with one mean
- second-moment: The second central moment
- covariance: Covariance and correlation
- sums: Variance of sums and averages (main result)
- correlated: Correlated and finite-population averages
- chebyshev: Chebyshev's inequality and error bars
- total: Total variance
- batch: Batch losses with shared negatives
- evidence: Correlated repetitions in benchmarks
- limits: What variance does not measure

## Appendix

- appendix-sample: the sample variance
- appendix-numerics: computing a variance in floating point

## Left to other chapters

- expectation: the mean and conditional expectation
- monte-carlo: turning a standard deviation into an interval
- statistical-bias-variance: the bias of an estimator beside its variance
- sgd: the variance of a minibatch gradient and its effect on training
- pca: directions of largest variance of a vector
