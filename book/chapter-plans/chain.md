---
title: "Chain rule and Jacobian-vector products"
part: 0
tier: full
status: published
tour: true
map-parent: gradients
question: "How does a change in an early layer affect a later loss?"
essence: "The derivative of a composition of maps is the composition of their derivatives, provided each map is differentiable at the point it receives. A small change early in a network can therefore be carried to the loss layer by layer without forming a Jacobian, but the result holds only to first order."
graph-edges:
  needs: [gradients, matmul]
  coveredBy: [backprop]
research:
  pack: false
  sources: [baydin-ad]
---

## Topics

- problem: Effect of an early change on a later loss
- derivative: The derivative as a linear map
- chain-rule: The chain rule for differentiable maps (main result)
- jvp: Jacobian-vector products
- example: A perturbation through a two-layer network
- cost: Cost of the full Jacobian and of its products

## Left to other chapters

- gradients: the gradient of a scalar loss and steepest descent
- backprop: applying the chain rule from the loss backwards, and its memory
- initialisation: sensitivities that shrink or grow with depth
