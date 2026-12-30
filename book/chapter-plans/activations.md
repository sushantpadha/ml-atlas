---
title: "Activations and saturation"
part: 2
tier: full
status: published
tour: true
map-parent: mlp
question: "Why does an MLP need nonlinear activations, and when do they block learning?"
essence: "Stacked affine layers compute only an affine map, so a network puts a nonlinear function between them. Backpropagation multiplies the gradient at each unit by the derivative of that function, so a saturated unit, where the derivative is near zero, passes little gradient back."
graph-edges:
  needs: [mlp, gradients, backprop]
  coveredBy: [initialisation]
  sameIdea:
    - { to: lasso, why: "The soft threshold of the lasso is a difference of two shifted ReLUs. The flat region that stops a gradient in a network gives the lasso its exact zeros." }
research:
  pack: false
  sources: [lecun98b, glorot10, glorot11, gelu, he15, murphy]
---

## Topics

- introduction: Introduction and history
- derivative: The derivative along a path (main result)
- dead: Dead units
- choice: Choice of activation
- limits: Limits and open questions

## Left to other chapters

- mlp: what learned features are and why they need a nonlinearity
- initialisation: the weight variance that compensates for an activation
- lasso: soft thresholding and why it gives exact zeros
- swiglu: the gated activation of a feed-forward layer
- transformer-mlp: the activation inside a transformer block
