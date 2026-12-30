---
title: "Naive matmul"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "How much data does a threadwise matrix product reread?"
essence: "A simple output-per-thread kernel reloads input elements across many outputs instead of reusing tiles."
graph-edges:
  needs: [matmul, cuda-kernel]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cudaguide, cudabest, ampere, ampere-tuning]
---

## Topics

- kernel: One thread for each output
- requests: Input word requests
- warps: What each warp fetches
- time: Time bounds from arithmetic and input traffic
- reuse: Reuse inside one thread

## Old plan, to trim

Count repeated loads per output. Cache-tiled-matmul groups reuse.
