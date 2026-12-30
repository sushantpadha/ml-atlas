---
title: "CUDA blocks and grids"
part: 6
tier: standard
status: reviewed
map-parent: cuda-kernel
question: "Why group threads into blocks?"
essence: "Threads in a block can cooperate through shared memory and barriers on one SM."
graph-edges:
  needs: [cuda-kernel]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cudapg, volta-latency]
---

## Topics

- why: Block residency and grid barriers
- coords: Two sets of coordinates
- cooperate: What a block can share
- scope: Tile reuse and block size

## Old plan, to trim

Distinguish grid coordinates and local cooperation. Shared-memory sets the reuse scope.
