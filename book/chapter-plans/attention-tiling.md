---
title: "Tile attention"
part: 6
tier: standard
status: reviewed
map-parent: attention-matrix
question: "How can attention avoid storing the full score matrix?"
essence: "Process query and key blocks in fast memory and accumulate output blocks incrementally."
graph-edges:
  needs: [attention-matrix, shared-memory]
  sameIdea:
    - { to: memory, why: "Keep data close until all its uses are done." }
    - { to: gpu-tiled-matmul, why: "Load a tile of each input and combine them on chip." }
    - { to: linear-attention, why: "Without the softmax the square can be avoided by regrouping." }
research:
  pack: false
  sources: [flash, flash2, ampere]
---

## Topics

- patch: Tiling without the softmax
- count: Memory traffic and space
- catch: Why the softmax does not yet fit

## Old plan, to trim

Tile both products before restoring normalisation. Softmax-tiling-problem explains the obstacle.
