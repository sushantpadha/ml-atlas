---
title: "Expectation"
part: 0
tier: full
status: published
tour: true
map-parent: random-variables
question: "What single number averages outcomes according to their probabilities?"
essence: "The expectation of a quantity weights each of its values by its probability, and is finite when the absolute values have a finite weighted sum. It is linear however strongly the terms depend on each other, but it does not in general commute with a nonlinear function."
graph-edges:
  needs: [random-variables]
research:
  pack: true
  sources: [durrett-probability, grinstead-snell, boyd-convex, blitzstein-hwang, ssbd, vapnik91, tiny, clip]
---

## Topics

- history: From the mean of a list to the risk of a model
- integral: Expectation as an integral against the law
- linearity: Linearity under dependence (main result)
- transforms: Functions of random variables and Jensen's inequality
- conditional: Conditional expectation and the tower property
- risk: Population risk
- batch: The expected loss of a batch
- limits: Limits of the mean as a summary

## Appendix

- appendix-integral: the construction of the integral
- appendix-exchange: differentiating under the expectation

## Left to other chapters

- random-variables: the law that the average is taken against
- variance: the spread of a quantity around its expectation
- monte-carlo: how closely an average over samples approximates it
- generalisation: expected loss after parameters are fitted to a sample
- cross-entropy: the log loss, whose expectation can be infinite
- policy-gradients: differentiating an expectation whose law has parameters
