---
title: "Random variables"
part: 0
tier: full
status: reviewed
tour: true
map-parent: null
question: "How do we represent an uncertain outcome numerically?"
essence: "A random variable maps each possible outcome to a number and has a probability distribution."
graph-edges:
  needs: []
research:
  pack: true
  sources: [kolmogorov1933, grinstead-snell, murphy, durrett-probability, ross-probability, shafer-vovk18, miller-mathword]
---

## Topics

- history: From events to numbers
- definition: Outcomes, events and random variables
- law: The distribution as a pushforward measure
- descriptions: Mass, density and cumulative distribution functions
- functions: Functions of a random variable
- relu: A rectified unit with a uniform input
- joint: Equality in distribution and joint distributions
- limits: What a distribution does not record

## Appendix

- appendix-measure: measurability

## Old plan, to trim

(packed). Define a random variable as a map from outcomes to values and derive its law from preimages. Use mass, density and the cumulative distribution function to describe that law. A ReLU of a uniform input on [-1, 1] gives a worked example with both an atom and a density. Leave expectation and sampling to their own chapters.
