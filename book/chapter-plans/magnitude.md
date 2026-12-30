---
title: "Magnitude pruning"
part: 5
tier: standard
status: published
map-parent: redundancy
question: "Can small weights go first?"
essence: "Magnitude pruning zeroes the weights of smallest absolute value and retrains the rest with those zeros fixed. When the gradient is near zero and every weight has the same positive curvature, the smallest weight is, to second order, also the one whose removal alone raises the loss least."
graph-edges:
  needs: [gradients]
  coveredBy: [structured]
research:
  pack: false
  sources: [han]
---

## Topics

- question: Choosing weights to remove
- taylor: The loss change from one deletion (main result)
- scale: Dependence on parameterisation
- retrain: Retraining with a fixed mask
- limits: Sparse storage and dense arithmetic

## Left to other chapters

- structured: removing whole units so that the matrices shrink
- lottery: whether the surviving weights need their original starting values
- redundancy: which matrices are worth shrinking
