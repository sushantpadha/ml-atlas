---
title: "Coalesced access"
part: 6
tier: standard
status: reviewed
map-parent: cuda-blocks
question: "Why does the address pattern of neighboring threads matter?"
essence: "Contiguous accesses by a warp combine into fewer memory transactions."
graph-edges:
  needs: [cuda-blocks, memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cudabest, ampere]
---

## Topics

- segment: Global memory segments
- count: Counting segments from addresses
- caches: Cache reuse and shared memory

## Old plan, to trim

Count memory transactions for lane addresses. Tiled matmul chooses a load layout.
