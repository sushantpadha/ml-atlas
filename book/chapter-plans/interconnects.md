---
title: "GPU interconnects"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "What limits communication between GPUs?"
essence: "Link bandwidth and latency determine the cost of moving tensors between devices."
graph-edges:
  needs: [memory]
  coveredBy: [zero]
  sameIdea:
    - { to: bandwidth, why: "Bytes divided by a rate also bound the time between GPUs." }
    - { to: occupancy, why: "Latency times bandwidth is the number of bytes that must be under way." }
research:
  pack: false
  sources: [scaling-gpus, h100, cudabest, t4, zero-paper]
---

## Topics

- wall: The links and their rates
- message: The cost of one message
- shape: Inside a server and between servers

## Old plan, to trim

Price transfers across different links. Collective operations combine those paths.
