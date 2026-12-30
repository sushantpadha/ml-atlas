---
title: "Arithmetic intensity"
part: 6
tier: full
status: reviewed
tour: true
map-parent: bandwidth
question: "Which ratio connects a kernel's work to data movement?"
essence: "Arithmetic intensity is useful FLOPs divided by bytes transferred from the memory level being studied."
graph-edges:
  needs: [bandwidth]
  coveredBy: [profiling]
research:
  pack: false
  sources: [roofline-paper, scaling-roofline, ampere, h100]
---

## Topics

- ratio: Operations per byte
- traffic: Traffic of a tiled matrix product
- balance: The balance point of the machine

## Old plan, to trim

Recount operations per byte after reuse. Roofline converts the ratio to a limit.
