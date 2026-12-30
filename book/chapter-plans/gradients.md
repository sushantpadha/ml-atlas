---
title: "Gradients"
part: 0
tier: full
status: published
tour: true
map-parent: null
question: "To lower one number that depends on a million parameters, which way should they all move?"
essence: "Where a loss is differentiable, its gradient predicts to first order how every small change of the parameters changes the loss. Among steps of equal Euclidean length the negative gradient lowers it fastest, and another way of measuring length gives another steepest direction."
graph-edges:
  needs: [dot, matmul]
research:
  pack: true
  sources: [direction, calculus]
---

## Topics

- hill: Choosing a change of many parameters
- map: The gradient of a quadratic loss
- bill: First-order change and the Euclidean theorem (main result)
- norms: Steepest descent for a general norm
- step: Length of the step
- probe: Estimating slopes from loss values
- kinks: Points without a derivative
- limits: Limits of the gradient

## Left to other chapters

- chain: the chain rule and Jacobian-vector products
- backprop: computing the whole gradient, its cost and its memory
- curvature: the Hessian and the condition number
- sgd: gradients estimated from samples and the choice of step size
- adam: a step size for each coordinate
- initialisation: gradients that shrink or grow with depth
- policy-gradients: gradients of an expected loss over discrete choices
