---
title: "Sampling"
part: 0
tier: full
status: reviewed
tour: true
map-parent: expectation
question: "How do we draw values, and whole batches, that follow a given law?"
essence: "To sample from a law is to produce a random variable with that law, and one uniform number suffices for any law on the real line, through its quantile function. A batch also has a joint law fixed by how it is drawn, so draws with and without replacement can agree at every position and still differ as batches."
graph-edges:
  needs: [random-variables, expectation]
research:
  pack: true
  sources: [grinstead-snell, ross-probability, blitzstein-hwang, bishop, ssbd, murphy, laion400m, tiny, tiny-supp, tinyclip-loader]
---

## Topics

- introduction: From a probability law to data
- inverse: Inverse transform sampling
- independence: Independent and identically distributed draws
- replacement: Sampling with and without replacement (main result)
- construction: The law of a constructed dataset
- tinyclip: Image-caption batches in TinyCLIP
- limits: Limits and open questions

## Appendix

- random-dataset: The empirical law of a random dataset

## Left to other chapters

- random-variables: laws, distribution functions and joint laws
- monte-carlo: the error of an average over draws
- sgd: what the order of the records does to the gradient
- clip: the loss computed on a batch of image and caption pairs
- infonce: negatives that are in fact matches
