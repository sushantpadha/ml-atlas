---
title: "ZeRO"
part: 6
tier: standard
status: published
map-parent: data-parallel
question: "How can data parallel training avoid replicating every training state?"
essence: "ZeRO gives each of N GPUs sole ownership of 1/N of the training state and moves gradients to owners and weights back, so a coordinate-wise optimiser makes the same updates as data parallelism, up to rounding. Of the 16 bytes per weight of mixed-precision Adam, stages 1 and 2 cut memory toward 4 and 2 at no extra traffic and stage 3 to 16/N at half as much again, while activation memory is not reduced."
graph-edges:
  needs: [data-parallel, adam]
  sameIdea:
    - { to: collectives, why: "Stage 1 cuts an all-reduce into its two halves, reduce-scatter and all-gather, and puts the optimiser step between them, so the traffic does not grow." }
research:
  pack: false
  sources: [zero-paper, parameter-server, cross-replica-sharding, scaling-gpus]
---

## Topics

- copies: Redundancy in data parallelism
- middle: Updating between the halves of an all-reduce (main result)
- table: The three stages
- stage3: Sharding the parameters
- same: What stays the same and what does not
- evidence: What was measured

## Left to other chapters

- data-parallel: averaging gradients and the tokens needed per GPU
- collectives: reduce-scatter, all-gather and the all-reduce bound
- fsdp: PyTorch's schedule for stage 3
- precision: the storage convention for mixed-precision Adam
- adam: the moment estimates
- checkpointing: reducing activation memory
- tensor-parallel: splitting layers and their activations
