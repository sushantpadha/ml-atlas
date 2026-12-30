---
title: "Why we divide by the square root of d_h"
part: 3
tier: full
status: published
tour: true
map-parent: attention
question: "Why divide query-key dot products by the square root of head width?"
essence: "If the coordinates of a query and a key are independent with mean zero and variance one, their dot product has variance equal to the head width, and dividing by its square root brings the variance back to one. Weights then do not sharpen as heads widen at the start of training, with no guarantee once training has begun."
graph-edges:
  needs: [attention, variance, softmax]
  coveredBy: [attention]
research:
  pack: false
  sources: [transformer]
---

## Topics

- vote: Score gaps and the width of a head
- walk: A random walk with one step per coordinate
- row: The variance of a dot product (main result)
- gradient: Gradients of the scores and the values
- diagnose: What the divisor does not control

## Left to other chapters

- attention: the softmax lookup, its gradients and dilution on long sequences
- softmax: the derivatives of the softmax
- variance: the rules for variances of sums
- temperature: a tuned or learned divisor in contrastive training
- heads: dividing the model width among heads
