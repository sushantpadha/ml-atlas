---
title: "Post-training quantisation"
part: 5
tier: standard
status: published
map-parent: formats
question: "How do we choose a scale after training?"
essence: "Post-training quantisation puts the numbers of a trained model on a uniform grid without training it again, where a wide range rounds coarsely and a narrow one clips the outliers. The range that gives the smallest error in a tensor need not give the smallest error in the layer's output."
graph-edges:
  needs: [formats]
research:
  pack: false
  sources: [ptq, quant]
---

## Topics

- outlier: Outliers and the grid
- grid: Scale and zero point (main result)
- sweep: Choosing the clipping threshold
- heldout: Output error and validation
- transformer: Weight error and projection output error
- channels: Per-channel scales

## Appendix

- requantisation: Integer requantisation

## Left to other chapters

- formats: floating point spacing and the uniform integer grid
- qat: adapting the weights to rounding by further training
- precision: training in 16-bit floating point
- flashattention-3: FP8 attention and a scale for each tile
