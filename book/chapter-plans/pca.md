---
title: "Principal component analysis"
part: 1
tier: standard
status: reviewed
map-parent: null
question: "Which lower-dimensional directions retain the most sample variance?"
essence: "Project centered data onto the leading right singular vectors."
graph-edges:
  needs: [svd, variance]
  sameIdea:
    - { to: linear, why: "Both draw a line. Regression measures misses along the target and PCA at a right angle." }
research:
  pack: false
  sources: [bishop, lora]
---

## Topics

- shadow: Projection onto a direction
- same: Maximum variance and minimum reconstruction error
- care: Scale, labels and the number of components
- lora: Low rank in large models

## Old plan, to trim

Maximise projected variance after centring. SVD supplies the computation.
