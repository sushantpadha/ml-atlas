---
title: "CUDA kernels"
part: 6
tier: standard
status: reviewed
map-parent: warps
question: "What does launching a GPU function create?"
essence: "A kernel launch creates a grid of thread blocks whose threads all run one function and compute from their coordinates which data to handle. With ceil(n/T) blocks of T threads and a guard i < n, every index below n is handled exactly once, in no guaranteed order."
graph-edges:
  needs: [warps]
  coveredBy: [profiling]
research:
  pack: false
  sources: [cudapg]
---

## Topics

- launch: One function, many threads
- index: From coordinates to an element (main result)
- code: The kernel and its launch
- order: No order between blocks

## Left to other chapters

- warps: how threads are cut into warps and issued
- cuda-blocks: block shapes, residency and cooperation
- synchronisation: waiting between threads
- coalescing: which index patterns move fewer bytes
- profiling: timing a kernel
