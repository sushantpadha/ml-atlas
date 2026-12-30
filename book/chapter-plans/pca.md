---
title: "Principal component analysis"
part: 1
tier: standard
status: published
map-parent: null
question: "Which lower-dimensional directions retain the most sample variance?"
essence: "Principal component analysis finds the r orthogonal directions that keep the most variance of centred data, which are also those that lose the least in squared reconstruction error, the leading right singular vectors of the data matrix. Variance is the only criterion, so the result depends on the units of each feature and ignores any labels."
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
- same: Maximum variance and minimum reconstruction error (main result)
- care: Scale, labels and the number of components
- lora: Low rank in large models

## Left to other chapters

- svd: the singular value decomposition
- low-rank: the best approximation of any matrix at a given rank
- linear: least squares with misses measured along the target
- lora: low-rank changes trained on the task loss
- mla: a short latent vector for cached attention
- autoencoders: learning the subspace by gradient descent
