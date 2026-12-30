---
title: "Collective communication"
part: 6
tier: standard
status: reviewed
map-parent: interconnects
question: "How do many GPUs combine or distribute tensors?"
essence: "All-reduce, reduce-scatter and all-gather move and combine data across a device group."
graph-edges:
  needs: [interconnects]
  coveredBy: [zero]
research:
  pack: false
  sources: [ring, scaling-gpus, zero-paper, torch-distributed]
---

## Topics

- root: The cost of summing on one GPU
- ring: The ring all-reduce
- family: Reduce-scatter, all-gather and all-to-all
- wait: Waiting, stragglers and in-network reduction

## Old plan, to trim

Trace ring reduction and gathering. Data-parallel supplies the gradient payload.
