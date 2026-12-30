---
title: "Regularisation"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can a high-capacity network fit training data without relying on brittle details?"
essence: "Regularisation is a change to training that aims at a lower error on held-out data, such as a penalty on the weights, random removal of units or stopping early. It can raise the training loss, and only held-out data can show whether it helped."
graph-edges:
  needs: [generalisation, mlp]
  coveredBy: [generalisation]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Fitting the training set and the ways to restrain it
- penalties: Penalties and constraints on the weights of a network
- dropout: Dropout and the rescaling of the surviving units (main result)
- stopping: Early stopping
- evidence: Measured effects in deep networks
- limits: Limits and open questions

## Left to other chapters

- generalisation: held-out error, and the stability bound that a penalty gives
- ridge: what a squared penalty does to a linear fit
- lasso: exact zeros from an absolute penalty
- adamw: weight decay under an adaptive optimiser
- augmentation: training on transformed copies of the inputs
- double-descent: the penalty that removes the peak at interpolation
- softmax: label smoothing
