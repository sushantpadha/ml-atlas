---
title: "Why we divide by the square root of d_h"
part: 3
tier: full
status: reviewed
tour: true
map-parent: attention
question: "Why divide query-key dot products by the square root of head width?"
essence: "With independent, centred, unit-variance coordinates, the dot product has variance d_h. Dividing by its square root restores unit variance."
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
- row: The variance of a dot product
- gradient: Gradients of the scores and the values
- diagnose: What the divisor does not control

## Old plan, to trim

Derive variance under independence. Temperature concerns a different source of logit scale.
