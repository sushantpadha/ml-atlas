---
title: "CPU and GPU"
part: 6
tier: full
status: reviewed
tour: true
map-parent: throughput
question: "Why do CPUs and GPUs allocate silicon differently?"
essence: "CPUs spend more hardware on low latency control while GPUs devote more to parallel arithmetic."
graph-edges:
  needs: [throughput]
  coveredBy: [profiling]
research:
  pack: false
  sources: [lee10, cudapg, cudabest, caqa6]
---

## Topics

- designs: Reducing and hiding memory latency
- bound: Ratio of roofline bounds
- evidence: Measured kernel speedups
- offload: Host-device transfer cost
- limits: Limits of GPU acceleration

## Old plan, to trim

Compare execution resources for independent work. SIMT explains GPU scheduling.
