---
title: "Momentum"
part: 0
tier: full
status: published
tour: true
map-parent: sgd
question: "How can an optimizer reduce zigzagging across a narrow valley?"
essence: "Momentum adds a fraction of the previous step to each new one, so gradients that keep their sign accumulate and gradients that alternate largely cancel. On a quadratic with exact gradients a tuned step and fraction improve the dependence on the condition number to its square root, but they do not remove the error floor caused by sampling noise."
graph-edges:
  needs: [sgd]
  coveredBy: [sgd]
research:
  pack: false
  sources: [sutskever13, bcn18, lessard16, goyal17, kidambi18, shallue19]
---

## Topics

- valley: One step size for two curvatures
- filter: The momentum buffer as a filter
- quadratic: The recurrence on a quadratic (main result)
- conventions: Buffer conventions in code
- noise: Momentum and sampling noise

## Left to other chapters

- sgd: convergence with sampled gradients and accelerated variants
- curvature: the condition number and the zigzag
- adam: one step size for each coordinate
- decay: lowering the step size over training
