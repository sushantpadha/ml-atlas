---
title: "Momentum"
part: 0
tier: full
status: reviewed
tour: true
map-parent: sgd
question: "How can an optimizer reduce zigzagging across a narrow valley?"
essence: "It adds a geometrically weighted sum of past gradients to each update."
graph-edges:
  needs: [sgd]
  coveredBy: [sgd]
research:
  pack: false
  sources: [mml]
---

## Topics

- valley: One step size for two curvatures
- filter: The momentum buffer as a filter
- quadratic: The recurrence on a quadratic
- conventions: Buffer conventions in code
- noise: Momentum and sampling noise

## Old plan, to trim

Track a running direction through a narrow valley. Adam adds coordinate scales.
