---
title: "Matmul tiled for GPUs"
part: 6
tier: standard
status: published
map-parent: cache-tiled-matmul
question: "How does a block reuse matrix values across GPU threads?"
essence: "A thread block computes one tile of C = AB by staging a b by b tile of A and of B at a time in shared memory, so each staged entry serves b multiply-adds. When b divides n, input loads fall to 2n^3/b words, while shared memory grows as b^2 and each step needs two barriers."
graph-edges:
  needs: [naive-matmul, shared-memory, synchronisation, coalescing, roofline]
  sameIdea:
    - { to: memory, why: "The blocked order of one cache level, done by a thread block: a tile is copied into shared memory and reused many times before the next one." }
    - { to: arithmetic-intensity, why: "Both count the traffic of a tiled product: the tile width sets the operations per byte, here with the tiles staged by a thread block." }
research:
  pack: false
  sources: [cudabest, ampere, gpu]
---

## Topics

- waste: Repeated loads in a matrix product
- share: Input tiles and traffic (main result)
- barriers: Block synchronization and implementation

## Left to other chapters

- naive-matmul: request counts with one thread per output
- cache-tiled-matmul: tiling for a CPU cache and the lower bound on reads
- shared-memory: staging and bank conflicts
- synchronisation: why the loop needs two barriers
- coalescing: counting the segments a warp requests
- tensor-cores: the matrix unit and the tile sizes it needs
- occupancy: how block resources limit resident warps
- arithmetic-intensity: the 2n^3/b input count, operations per byte and the balance point
