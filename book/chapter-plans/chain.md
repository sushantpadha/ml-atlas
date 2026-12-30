---
title: "Chain rule and Jacobian-vector products"
part: 0
tier: full
status: reviewed
tour: true
map-parent: gradients
question: "How does a change in an early layer affect a later loss?"
essence: "Compose local derivatives. A Jacobian-vector product propagates a perturbation without forming the full Jacobian."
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
- chain-rule: The chain rule for differentiable maps
- jvp: Jacobian-vector products
- example: A perturbation through a two-layer network
- cost: Cost of the full Jacobian and of its products

## Old plan, to trim

Propagate a perturbation through Jacobians. Backprop accumulates sensitivities in reverse.
