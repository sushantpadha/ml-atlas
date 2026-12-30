---
title: "Sampling"
part: 0
tier: full
status: reviewed
tour: true
map-parent: expectation
question: "How can we approximate a distribution without listing every outcome?"
essence: "Draw outcomes according to their probabilities and use the draws to estimate quantities."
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
- replacement: Sampling with and without replacement
- construction: The law of a constructed dataset
- tinyclip: Image-caption batches in TinyCLIP
- limits: Limits and open questions

## Appendix

- random-dataset: The empirical law of a random dataset

## Old plan, to trim

(packed). Start with inverse transform sampling. Compare ordered index draws with and without replacement, then use an image-caption batch to show how identical per-position distributions can yield different batch laws. Distinguish the sampling rule from changes due to dataset construction. Leave sampled-gradient estimators to `sgd`.
