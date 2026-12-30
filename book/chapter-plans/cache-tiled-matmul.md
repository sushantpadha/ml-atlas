---
title: "Matmul tiled for caches"
part: 6
tier: standard
status: reviewed
map-parent: naive-matmul
question: "How does blocking reduce matrix traffic on a CPU?"
essence: "Multiplying matrices in b by b tiles that stay in cache lets each loaded input entry serve b multiply-adds, so an n by n product reads about 2n^3/b input words instead of a number that grows as n^3 without the 1/b. A real cache may not keep the tiles, because it evicts by age and is divided into sets."
graph-edges:
  needs: [matmul, memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [smith-lb, goto]
---

## Topics

- lines: Cache-line traffic in the triple loop
- tiles: Blocking all three loops (main result)
- which: Keeping one input tile resident
- limits: Associativity, pages and further levels

## Left to other chapters

- memory: reuse by reordering with one cache level
- naive-matmul: one thread per output on a GPU
- gpu-tiled-matmul: tiles held in shared memory and shared by threads
- arithmetic-intensity: operations per byte of a tiled product
- roofline: whether traffic limits the run time
