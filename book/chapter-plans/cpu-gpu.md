---
title: "CPU and GPU"
part: 6
tier: full
status: published
tour: true
map-parent: throughput
question: "Why do CPUs and GPUs allocate silicon differently?"
essence: "A CPU spends much of its chip on finishing one thread soon, a GPU on arithmetic units and the registers of waiting threads, which pays only with enough independent work. At any one ratio of operations to bytes moved, the ratio of their peak-rate bounds lies between the ratios of their arithmetic peaks and of their memory bandwidths."
graph-edges:
  needs: [throughput]
  coveredBy: [roofline]
research:
  pack: false
  sources: [lee10, cudapg, cudabest, caqa6]
---

## Topics

- designs: Reducing and hiding memory latency
- bound: Ratio of roofline bounds (main result)
- evidence: Measured kernel speedups
- offload: Host-device transfer cost
- limits: Limits of GPU acceleration

## Left to other chapters

- throughput: Little's law
- roofline: the bound set by a peak rate and a bandwidth
- simt: what a GPU lane is and how a warp shares one instruction
- warps: hiding a wait by issuing from another warp
- bandwidth: the rates of memory and of the link to the host
