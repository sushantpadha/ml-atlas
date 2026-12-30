---
title: "Shared memory"
part: 6
tier: standard
status: reviewed
map-parent: cuda-blocks
question: "How can cooperating threads reuse data without returning to device memory?"
essence: "Threads in a block stage a tile in on-chip shared memory and read it repeatedly."
graph-edges:
  needs: [cuda-blocks, memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cuda-writing, cuda-capabilities, cudabest, volta-latency]
---

## Topics

- reread: Overlapping inputs of a moving sum
- stage: Staging the input tile
- capacity: Shared-memory capacity
- banks: Shared-memory bank conflicts
- limits: Limits of staging

## Old plan, to trim

Stage a tile for cooperating threads. Synchronisation establishes safe reuse.
