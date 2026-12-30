---
title: "Throughput and latency"
part: 6
tier: full
status: reviewed
tour: true
map-parent: null
question: "Why can a GPU finish more training examples even if one job starts slower?"
essence: "Little's law says that in a system in equilibrium, the mean number of tasks in flight is their throughput times the mean time each spends inside. So a machine can finish more examples per second while each takes longer, if the work supplies enough independent tasks to keep in flight."
graph-edges:
  needs: []
  coveredBy: [profiling]
research:
  pack: false
  sources: [caqa6, volta-latency, cudapg, cudabest]
---

## Topics

- two-times: Latency and throughput
- little: Derivation of Little's law (main result)
- ceiling: Concurrency bounds
- trend: Historical bandwidth and latency trends
- limits: Limits of Little's law

## Left to other chapters

- cpu-gpu: how a GPU keeps thousands of threads resident
- warps: how many warps hide a memory wait
- roofline: the ceiling that operations per byte put on speed
- sgd: what a larger batch does to optimisation
- continuous-batching: the waiting that forming batches adds to requests
