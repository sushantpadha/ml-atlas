---
title: "GPU synchronisation"
part: 6
tier: standard
status: reviewed
map-parent: shared-memory
question: "When must threads wait before consuming a shared tile?"
essence: "A block barrier holds every thread until all threads of the block that have not exited arrive, and orders earlier memory accesses before later ones. A loop that refills one shared tile needs two barriers in each step, one before threads read what others wrote and one before the tile is overwritten."
graph-edges:
  needs: [shared-memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cuda-extensions, cuda-advanced, cudabest]
---

## Topics

- hazard: Dependencies in a shared tile
- barrier: Barrier placement in a tiled loop (main result)
- warp: Warp-level synchronisation
- everyone: Block-uniform barrier calls
- limits: Barrier scope and cost

## Left to other chapters

- shared-memory: staging a tile
- warps: reconvergence and independent thread scheduling
- cuda-blocks: what a block can share and why blocks are independent
- gpu-tiled-matmul: the tiled matrix kernel
