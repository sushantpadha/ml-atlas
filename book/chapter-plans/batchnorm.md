---
title: "Batch norm"
part: 2
tier: standard
status: researched
map-parent: residual
question: "What changes when a network resets the scale of its features from the data at every training step?"
essence: "Batch norm standardises each feature with the mean and variance of the current batch and then applies a learned scale and offset. With the small constant epsilon set to zero, the loss ignores the length of each weight vector that feeds a normaliser, and that length only sets how far a plain gradient step turns the vector."
graph-edges:
  needs: [mlp, variance, backprop]
research:
  pack: true
  sources: [d2l, ioffe2015batch, arora2018theoretical, santurkar18]
---

## Topics

- introduction: Feature scale after the first update and the history of normalisation
- transform: The batch normalising transform and its statistics at inference
- backward: The gradient through the batch statistics
- invariance: Scale invariance and the effective step size (main result)
- decay: Weight decay and the equilibrium weight norm
- shift: The covariate shift hypothesis
- smoothness: Smoothness of the loss as an explanation
- batch: Dependence of the output and the statistics on the batch
- evidence: Training speed, and networks without normalisation
- limits: Limits and open questions

## Appendix

- equilibrium: Convergence of the weight norm under weight decay
- weight-norm: Weight normalisation

## Left to other chapters

- layernorm: statistics within one token, the Jacobian of standardisation and the invariances of a weight matrix
- initialisation: the scale at the first step, and exploding gradients in plain normalised stacks
- block: where normalisation sits in a transformer
- adamw: weight decay outside an adaptive step
