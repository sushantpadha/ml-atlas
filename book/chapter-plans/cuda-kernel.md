---
title: "CUDA kernels"
part: 6
tier: standard
status: reviewed
map-parent: warps
question: "What does launching a GPU function create?"
essence: "A kernel launch creates a grid of thread blocks that execute the same device function."
graph-edges:
  needs: [warps]
  coveredBy: [profiling]
research:
  pack: false
  sources: [cudapg]
---

## Topics

- launch: One function, many threads
- index: From coordinates to an element
- code: The kernel and its launch
- order: No order between blocks

## Old plan, to trim

Map a launch index to an output and check tails. CUDA blocks group workers.
