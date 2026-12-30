---
title: "Ridge regression"
part: 1
tier: standard
status: reviewed
map-parent: linear
question: "How can we discourage large linear-regression coefficients?"
essence: "Add the squared coefficient norm to the fit loss."
graph-edges:
  needs: [linear]
  coveredBy: [linear]
  sameIdea:
    - { to: adamw, why: "Both shrink the weights by a fixed factor in every step." }
    - { to: priors-map, why: "The penalty is the negative log of a Gaussian belief about the weights." }
  fixes:
    - { to: linear, why: "An L2 penalty stabilises least-squares fits when features are collinear or outnumber examples.", source: ridgeesl }
research:
  pack: false
  sources: [bishop, esl, ridgeesl, weightdecay, adamw]
---

## Topics

- twins: Instability under collinear features
- shrink: Shrinkage along singular directions
- belief: Gaussian prior and feature scale
- decay: Weight decay

## Old plan, to trim

Stabilise correlated predictors with a quadratic penalty. Compare lasso at zero.
