---
title: "Number formats"
part: 5
tier: standard
status: reviewed
map-parent: redundancy
question: "Which numbers fit in a fixed bit budget?"
essence: "With a fixed number of bits, a number format trades range against precision. Floating point spaces its values in proportion to their size, so an update below half the local gap is lost on rounding to nearest, while an integer grid has the same gap everywhere."
graph-edges:
  needs: [precision]
  coveredBy: [ptq]
research:
  pack: false
  sources: [mixed, quant]
---

## Topics

- budget: Range and precision
- grid: Spacing of floating point values (main result)
- round: Rounding an update
- integer: Uniform integer grids

## Left to other chapters

- precision: mixed precision training and where 32 bits are kept
- loss-scaling: moving small gradients back into the FP16 range
- ptq: choosing the range of an integer grid
