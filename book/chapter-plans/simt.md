---
title: "SIMT execution"
part: 6
tier: full
status: reviewed
tour: true
map-parent: cpu-gpu
question: "How does one instruction run across many data elements?"
essence: "In SIMT execution you write the program of one thread and the hardware issues each instruction to a warp of 32 threads at once. Threads of a warp that take different branches are served one path at a time, which leaves lanes idle and costs time when issuing instructions is the limit."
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
- divergence: Lane efficiency under divergence (main result)
- rare: Probability of warp divergence
- avoid: Uniform branches and predication
- limits: Performance limits and scheduling

## Left to other chapters

- cpu-gpu: why a GPU spends its chip on many threads
- warps: which warp issues next, masks over time and reconvergence
- cuda-kernel: launching the threads
- synchronisation: ordering data that lanes exchange
- roofline: the peak and bandwidth bounds that divergence sits under
