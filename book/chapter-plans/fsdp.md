---
title: "Fully sharded data parallelism"
part: 6
tier: standard
status: reviewed
map-parent: zero
question: "How does PyTorch shard a model while retaining data parallel updates?"
essence: "FSDP gathers parameter shards for computation and reshards them after use."
graph-edges:
  needs: [zero]
  coveredBy: [zero]
  sameIdea:
    - { to: checkpointing, why: "A recomputed block can use the weights gathered for its backward pass." }
research:
  pack: false
  sources: [fsdp-paper, zero-paper, scaling-gpus]
---

## Topics

- borrow: Gathering one unit at a time
- early: Overlapping gathers with computation
- use: Wrapping units in PyTorch

## Old plan, to trim

Trace a layer's gather, release and reduction. Account for transient memory beyond ZeRO's steady state.
