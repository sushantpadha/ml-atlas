---
title: "Loss scaling"
part: 6
tier: standard
status: reviewed
map-parent: precision
question: "How can half precision preserve small gradients?"
essence: "Multiplying the loss by a constant S before backpropagation multiplies every gradient by S, so small ones can survive float16 rounding, and dividing by S in float32 before the update restores their size. S must also keep the largest scaled gradient from overflowing."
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
- slide: Scaling the backward pass (main result)
- search: Dynamic scale selection
- order: Unscaling before clipping

## Left to other chapters

- precision: choosing a format and keeping float32 master weights
- formats: how floating point numbers are laid out
- accumulation: adding gradients over microbatches
- t-squared: the other known factor on gradients, from a distillation temperature
