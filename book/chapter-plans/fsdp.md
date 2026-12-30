---
title: "Fully sharded data parallelism"
part: 6
tier: standard
status: published
map-parent: zero
question: "How does PyTorch shard a model while retaining data parallel updates?"
essence: "FSDP is PyTorch's form of ZeRO stage 3: each GPU keeps 1/N of the training state and gathers the whole weights of one unit of the model only while it computes, so the extra memory is set by the largest unit. It sends half as much again as plain data parallelism by default, and, with 16-bit weights and gradients, the extra gathers hide behind neighbouring units only above about C/W tokens per GPU, for compute rate C and link bandwidth W."
graph-edges:
  needs: [zero]
  coveredBy: [zero]
  sameIdea:
    - { to: checkpointing, why: "Both drop something after the forward pass and get it back for the backward pass, weights by a second gather here and activations by recomputing there; one gathered copy serves both." }
research:
  pack: false
  sources: [fsdp-paper, zero-paper, scaling-gpus]
---

## Topics

- borrow: Gathering one unit at a time (main result)
- early: Overlapping gathers with computation
- use: Wrapping units in PyTorch

## Left to other chapters

- zero: the three stages and their memory and traffic
- data-parallel: the tokens needed to hide traffic
- collectives: all-gather and reduce-scatter
- interconnects: the link rates
- checkpointing: recomputing activations
