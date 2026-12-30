---
title: "Tensor cores"
part: 6
tier: standard
status: published
map-parent: gpu-tiled-matmul
question: "Why can suitable matrix products run much faster than scalar arithmetic?"
essence: "A tensor core computes D = C + AB on small matrix tiles as one operation and reuses each input across many multipliers, which gives a far higher peak for supported number formats. Reaching that peak takes more operations per byte of memory traffic, so traffic and other operations limit programs sooner."
graph-edges:
  needs: [gpu-tiled-matmul]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [ampere, h100, scaling-gpus, flash2, triton-paper, torch-matmul-precision]
---

## Topics

- operands: Operand reuse in a matrix product (main result)
- appetite: Tile sizes for faster arithmetic
- rest: The cost of the other operations

## Left to other chapters

- gpu-tiled-matmul: the tiled matrix kernel
- roofline: the bound and its ridge point
- precision: choosing number formats in training
- flashattention-2: cutting work outside matrix products in attention
- prefill-decode: arithmetic and memory time when serving a model
