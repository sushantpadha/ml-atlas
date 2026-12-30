---
title: "Convolution"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can one image feature detector work at every location?"
essence: "A convolution applies the same local weights across spatial positions, sharing parameters and preserving spatial structure."
graph-edges:
  needs: [matmul, shapes]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Derive local weight sharing and output shape. LeNet assembles layers.
