---
title: "SIMT execution"
part: 6
tier: full
status: reviewed
tour: true
map-parent: cpu-gpu
question: "How does one instruction run across many data elements?"
essence: "SIMT issues one instruction to a group of threads, with divergence serialising different paths."
graph-edges:
  needs: [cpu-gpu]
  coveredBy: [profiling]
research:
  pack: false
  sources: [cudapg, lindholm08, fung07, caqa6]
---

## Topics

- one-instruction: SIMT and SIMD
- reduction: Divergence in a reduction
- mapping: Threads, warps and lanes
- divergence: Lane efficiency under divergence
- rare: Probability of warp divergence
- avoid: Uniform branches and predication
- limits: Performance limits and scheduling

## Old plan, to trim

Map threads to shared instructions. Warps handles divergent control flow.
