---
title: "Warps and SMs"
part: 6
tier: full
status: reviewed
tour: true
map-parent: simt
question: "Where do GPU threads actually execute?"
essence: "A streaming multiprocessor schedules instructions for groups of CUDA threads called warps."
graph-edges:
  needs: [simt]
  coveredBy: [profiling]
research:
  pack: false
  sources: [cudapg, voltawp, volta-latency, fung07]
---

## Topics

- place: Where the threads of a block live
- reduction: Waiting warps during a reduction
- hide: How many warps hide a wait
- branch: One warp, two paths
- rejoin: Reconvergence before and after Volta

## Old plan, to trim

Trace active lanes through branches. Occupancy counts resident groups.
