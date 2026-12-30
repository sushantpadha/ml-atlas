---
title: "Ridge regression"
part: 1
tier: standard
status: reviewed
map-parent: linear
question: "How can we discourage large linear-regression coefficients?"
essence: "Ridge regression adds a positive multiple of the squared weight norm to the squared error. This makes the solution unique and shrinks it most along the directions that the data determine least."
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
- shrink: Shrinkage along singular directions (main result)
- belief: Gaussian prior and feature scale
- decay: Weight decay

## Left to other chapters

- linear: the normal equations and the variance of the weights
- lasso: the absolute penalty and exact zeros
- priors-map: priors and posterior modes in general
- adamw: weight decay under an adaptive step
- double-descent: the minimum-norm fit when weights outnumber examples
