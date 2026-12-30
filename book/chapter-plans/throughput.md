---
title: "Throughput and latency"
part: 6
tier: full
status: reviewed
tour: true
map-parent: null
question: "Why can a GPU finish more training examples even if one job starts slower?"
essence: "Training rewards many completed operations per second, so parallel throughput matters more than one operation's latency."
graph-edges:
  needs: []
  coveredBy: [profiling]
research:
  pack: false
  sources: [caqa6, volta-latency, cudapg, cudabest]
---

## Topics

- two-times: Latency and throughput
- little: Derivation of Little's law
- ceiling: Concurrency bounds
- trend: Historical bandwidth and latency trends
- limits: Limits of Little's law

## Old plan, to trim

Distinguish work per second from single-request latency. Roofline adds resource ceilings.
