---
title: "Shared memory"
part: 6
tier: standard
status: reviewed
map-parent: cuda-blocks
question: "How can cooperating threads reuse data without returning to device memory?"
essence: "Threads of a CUDA block can copy data into shared memory once and then all read it there. This cuts global-memory requests when the block uses each staged word more than once and the tile fits, although a cache may already have served some of the repeats."
graph-edges:
  needs: [cuda-blocks, memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cuda-writing, cuda-capabilities, cudabest, volta-latency]
---

## Topics

- reread: Overlapping inputs of a moving sum
- stage: Staging the input tile (main result)
- capacity: Shared-memory capacity
- banks: Shared-memory bank conflicts
- limits: Limits of staging

## Left to other chapters

- cuda-blocks: block residency and thread coordinates
- synchronisation: barriers and data races
- coalescing: global memory segments
- memory: cache against shared memory, and their latencies
- occupancy: shared memory as a limit on resident warps
- gpu-tiled-matmul: tiling a matrix product
