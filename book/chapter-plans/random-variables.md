---
title: "Random variables"
part: 0
tier: full
status: published
tour: true
map-parent: null
question: "How do we represent an uncertain outcome numerically?"
essence: "A random variable is a fixed function on a set of outcomes, so the probability on the outcomes gives it a distribution over its values. That distribution answers every question about the number alone, but does not record how the number depends on any other quantity."
graph-edges:
  needs: []
research:
  pack: true
  sources: [kolmogorov1933, grinstead-snell, murphy, durrett-probability, ross-probability, shafer-vovk18, miller-mathword]
---

## Topics

- history: From events to numbers
- definition: Outcomes, events and random variables
- law: The distribution as a pushforward measure (main result)
- descriptions: Mass, density and cumulative distribution functions
- functions: Functions of a random variable
- relu: A rectified unit with a uniform input
- joint: Equality in distribution and joint distributions
- limits: What a distribution does not record

## Appendix

- appendix-measure: measurability

## Left to other chapters

- expectation: the average of a quantity under its law
- variance: spread and covariance
- sampling: how to draw values with a given law
- entropy: uncertainty as a property of a law
- bayes: updating a probability on an observation
- discriminative-generative: which part of a joint law a model describes
- chain: the Jacobian that enters a change of variables
