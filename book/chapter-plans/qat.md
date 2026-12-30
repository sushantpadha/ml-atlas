---
title: "Quantisation-aware training"
part: 5
tier: standard
status: reviewed
map-parent: ptq
question: "Can weights adapt to rounding?"
essence: "Quantisation-aware training rounds weights and activations in the forward pass and treats rounding as the identity inside the representable range in the backward pass. The gradient is biased, but it lets a real-valued copy of each weight gather small steps until its rounded value changes."
graph-edges:
  needs: [ptq, backprop]
  coveredBy: [ptq]
  tradesOff:
    - { to: ptq, why: "Training with rounding in the forward pass lets the weights adapt to the grid and reach lower bit widths. It needs further training on labelled data, which post-training quantisation avoids.", source: ptq }
research:
  pack: false
  sources: [quant, ptq]
---

## Topics

- flat: The derivative of rounding
- surrogate: The straight-through estimator (main result)
- trace: A worked trajectory
- export: Matching the deployed kernel

## Left to other chapters

- ptq: choosing the scale and zero point of the grid
- formats: integer grids and floating point rounding
- backprop: how gradients reach the weights
