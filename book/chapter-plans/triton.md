---
title: "Triton"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "How can a kernel author express tiled GPU work above raw CUDA threads?"
essence: "Triton programs operate on blocks of tensor elements and compile to GPU kernels."
graph-edges:
  needs: [cuda-kernel, gpu-tiled-matmul]
  sameIdea:
    - { to: flashattention, why: "The tile program has the same loop as the derivation." }
research:
  pack: false
  sources: [triton-intro, triton-paper, triton-softmax, triton-matmul, flash3, flash4]
---

## Topics

- level: The tile as the unit of programming
- fuse: A fused softmax over rows
- attend: A single-pass attention kernel
- limits: Choices left to the author

## Old plan, to trim

Express a tiled program and fused reductions. Torch-compile starts with a graph.
