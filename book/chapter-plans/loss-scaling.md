---
title: "Loss scaling"
part: 6
tier: standard
status: reviewed
map-parent: precision
question: "How can half precision preserve small gradients?"
essence: "Scale the loss before backpropagation and unscale gradients before the optimiser step."
graph-edges:
  needs: [precision]
  coveredBy: [precision]
  sameIdea:
    - { to: t-squared, why: "Both multiply gradients by a known constant and have to account for it." }
research:
  pack: false
  sources: [mixed, torchamp]
---

## Topics

- small: Gradient underflow in float16
- slide: Scaling the backward pass
- search: Dynamic scale selection
- order: Unscaling before clipping

## Old plan, to trim

Protect gradient range and undo the scale before updates. Distinguish t-squared.
