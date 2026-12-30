---
title: "Naive matmul"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "How much data does a threadwise matrix product reread?"
essence: "With one thread for each entry of an n by n product and no arranged reuse, the threads request 2n^3 input words although the inputs hold only 2n^2. Warps merge some requests and caches may serve others, but the program leaves that saving to chance."
graph-edges:
  needs: [matmul, cuda-kernel]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cudaguide, cudabest, ampere, ampere-tuning]
---

## Topics

- kernel: One thread for each output
- requests: Input word requests (main result)
- warps: What each warp fetches
- time: Time bounds from arithmetic and input traffic
- reuse: Reuse inside one thread

## Left to other chapters

- coalescing: the rule for which requests a warp merges
- cuda-kernel: the launch and its bounds guard
- cache-tiled-matmul: reordering the loops for a CPU cache
- gpu-tiled-matmul: sharing input tiles within a block
- arithmetic-intensity: operations per byte
- profiling: measuring device traffic
