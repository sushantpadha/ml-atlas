---
title: "Monte Carlo estimates"
part: 0
tier: full
status: published
tour: true
map-parent: sampling
question: "How can sampled values estimate an intractable expectation?"
essence: "The average of a function over n independent draws from one law estimates its expectation, with standard deviation equal to that of the function divided by the square root of n when the variance is finite. If rows that depend on one another are counted as independent, the reported error can be too small by a factor that more data of the same kind does not remove."
graph-edges:
  needs: [sampling, expectation, variance]
research:
  pack: true
  sources: [owen-mc, grinstead-snell, tiny, tiny-supp, recht]
---

## Topics

- estimation: Sample-mean estimation
- standard-error: Standard error and normal intervals (main result)
- dependence: Dependent draws in batch losses
- limits: Limits and open questions

## Appendix

- accuracy: Sampling error for zero-shot accuracy
- tails: Heavy tails and rare large losses

## Left to other chapters

- expectation: the quantity being estimated
- sampling: how the draws are produced
- variance: variance of sums of dependent terms
- policy-gradients: estimating the gradient of an expectation
- sgd: the noise of minibatch gradients
