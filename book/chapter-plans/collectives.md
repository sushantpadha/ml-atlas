---
title: "Collective communication"
part: 6
tier: standard
status: reviewed
map-parent: interconnects
question: "How do many GPUs combine or distribute tensors?"
essence: "An all-reduce leaves every one of N GPUs with the sum of their V-byte vectors, and a ring does it by sending 2V(N-1)/N bytes from each, the least the busiest GPU can send without compression or adding inside the network. This counts bytes only: for short vectors start-up time dominates and other algorithms are faster."
graph-edges:
  needs: [interconnects]
  coveredBy: [zero]
research:
  pack: false
  sources: [ring, scaling-gpus, zero-paper, torch-distributed]
---

## Topics

- root: The cost of summing on one GPU
- ring: The ring all-reduce (main result)
- family: Reduce-scatter, all-gather and all-to-all
- wait: Waiting, stragglers and in-network reduction

## Left to other chapters

- interconnects: the time of one message
- data-parallel: gradient traffic and when it can be hidden
- zero: updating between reduce-scatter and all-gather
- tensor-parallel: summing partial results inside a layer
- expert-parallel: sending tokens to experts with an all-to-all
