---
title: "The GPU memory hierarchy"
part: 6
tier: full
status: reviewed
tour: true
map-parent: warps
question: "Why can the same computation be fast or slow depending on data placement?"
essence: "Registers and shared memory are small and fast. Device memory is larger but costly to access."
graph-edges:
  needs: [warps]
  coveredBy: [profiling]
research:
  pack: false
  sources: [ampere, volta-latency, cudabest, gpu, cuda-capabilities]
---

## Topics

- budget: Capacity per thread
- distance: Latency and traffic
- reuse: Reuse by reordering
- check: Caches and shared memory

## Old plan, to trim

Locate registers, shared storage, caches and device memory. Bandwidth prices transfers.
