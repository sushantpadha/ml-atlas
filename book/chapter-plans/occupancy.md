---
title: "Occupancy"
part: 6
tier: standard
status: reviewed
map-parent: cuda-blocks
question: "Why can a kernel with few active warps stall?"
essence: "Register and shared-memory use limit resident warps, leaving fewer ready warps to hide latency."
graph-edges:
  needs: [cuda-blocks, warps]
  coveredBy: [gpu-tiled-matmul]
  sameIdea:
    - { to: roofline, why: "Too few warps in flight put a kernel far below the roof." }
    - { to: profiling, why: "A kernel far below both limits may have too few warps in flight." }
research:
  pack: false
  sources: [cudabest, volta-latency, gpu]
---

## Topics

- flight: Memory latency and bytes in flight
- room: Register and shared memory limits
- fix: Independent work within a warp

## Old plan, to trim

Relate resident warps to latency hiding. A residency ceiling does not predict throughput alone.
