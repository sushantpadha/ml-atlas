---
title: "Triton"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "How can a kernel author express tiled GPU work above raw CUDA threads?"
essence: "A Triton kernel is a program on tiles: the author chooses tile shapes, the grid and what each program loads, and the compiler assigns threads, coalesces loads and places shared memory and barriers. Traffic can then be counted from the source, apart from caching, but warps of one block cannot be given different jobs."
graph-edges:
  needs: [cuda-kernel, gpu-tiled-matmul]
  coveredBy: [gpu-tiled-matmul, flashattention]
  sameIdea:
    - { to: flashattention, why: "The single-pass attention kernel is FlashAttention's loop written on tiles: each program keeps a maximum, a mass and a partial output for its queries." }
research:
  pack: false
  sources: [triton-intro, triton-paper, triton-softmax, triton-matmul, flash3, flash4]
---

## Topics

- level: The tile as the unit of programming (main result)
- fuse: A fused softmax over rows
- attend: A single-pass attention kernel
- limits: Choices left to the author

## Left to other chapters

- gpu-tiled-matmul: the matrix product written with threads
- flashattention: the attention kernel as a tile program
- online-softmax: the running maximum and sums
- flashattention-3: a schedule that gives warps different roles
- coalescing: how neighbouring loads combine
- torch-compile: generating kernels from PyTorch
