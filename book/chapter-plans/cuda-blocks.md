---
title: "CUDA blocks and grids"
part: 6
tier: standard
status: reviewed
map-parent: cuda-kernel
question: "Why group threads into blocks?"
essence: "In an ordinary CUDA launch, the threads of one block are resident together on one SM, so they can share memory and wait for one another. Blocks are scheduled independently, so a grid may hold more blocks than the chip can at once, and a barrier across such a grid would never complete."
graph-edges:
  needs: [cuda-kernel]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cudapg, volta-latency]
---

## Topics

- why: Block residency and grid barriers (main result)
- coords: Two sets of coordinates
- cooperate: What a block can share
- scope: Tile reuse and block size

## Left to other chapters

- cuda-kernel: launching a grid and mapping threads to indices
- shared-memory: staging data and bank conflicts
- synchronisation: barrier rules and data races
- occupancy: how many blocks and warps fit on an SM
- coalescing: which addresses neighbouring threads should read
- gpu-tiled-matmul: tile size and traffic of a matrix product
