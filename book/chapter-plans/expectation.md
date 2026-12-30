---
title: "Expectation"
part: 0
tier: full
status: reviewed
tour: true
map-parent: random-variables
question: "What single number averages outcomes according to their probabilities?"
essence: "Expectation is the probability-weighted average of a random variable's values."
graph-edges:
  needs: [random-variables]
research:
  pack: true
  sources: [durrett-probability, grinstead-snell, boyd-convex, blitzstein-hwang, ssbd, vapnik91, tiny, clip]
---

## Topics

- history: From the mean of a list to the risk of a model
- integral: Expectation as an integral against the law
- linearity: Linearity under dependence
- transforms: Functions of random variables and Jensen's inequality
- conditional: Conditional expectation and the tower property
- risk: Population risk
- batch: The expected loss of a batch
- limits: Limits of the mean as a summary
- appendix-integral: Appendix: the construction of the integral
- appendix-exchange: Appendix: differentiating under the expectation

## Old plan, to trim

(packed). Define expectation as an integral against the law and give the conditions for linearity. Use a two-pair TinyCLIP batch to show how conditioning groups outcomes and why averaging a probability before taking its log changes the expected loss. Leave Monte Carlo estimation and its error to `monte-carlo`.
