---
title: "Tensor cores"
part: 6
tier: standard
status: reviewed
map-parent: gpu-tiled-matmul
question: "Why can suitable matrix products run much faster than scalar arithmetic?"
essence: "Tensor cores perform matrix multiply-accumulate on small tiles with supported data types."
graph-edges:
  needs: [gpu-tiled-matmul]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [ampere, h100, scaling-gpus, flash2, triton-paper, torch-matmul-precision]
---

## Topics

- operands: Operand reuse in a matrix product
- appetite: Tile sizes for faster arithmetic
- rest: The cost of the other operations

## Old plan, to trim

Trace matrix fragments and register traffic. Precision separates operand and accumulator formats.
