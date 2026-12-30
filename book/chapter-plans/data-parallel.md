---
title: "Data parallelism"
part: 6
tier: standard
status: published
map-parent: collectives
question: "How can GPUs train on different examples while sharing one model?"
essence: "Each GPU holds a copy of the model, computes a gradient on its own examples and combines it with the others by an all-reduce; for a mean of per-example losses and weights by shard size, every GPU then takes the step of the whole batch. At peak rates and with 16-bit gradients, the backward pass can hide this traffic only above about C/W tokens per GPU, for compute rate C and link bandwidth W, and every GPU holds the whole training state."
graph-edges:
  needs: [collectives, accumulation]
  sameIdea:
    - { to: arithmetic-intensity, why: "Both ask how much arithmetic each byte moved over a slow path pays for; here the number of tokens on a GPU sets it, as the tile size does in a matrix product." }
research:
  pack: false
  sources: [scaling-gpus, zero-paper, torchddp, megatron, goyal17, llama3]
---

## Topics

- same: Averaging gradients across GPUs (main result)
- tokens: Tokens per GPU needed to hide the all-reduce
- limits: Limits
- embedding-gather: Gradient averaging and embedding gathers

## Left to other chapters

- accumulation: adding gradients of small batches on one GPU
- collectives: the all-reduce and its traffic bound
- sgd: how batch size affects the number of steps
- zero: sharding the training state
- tensor-parallel: splitting layers across GPUs
- pipeline-parallel: splitting the model by depth
- expert-parallel: placing experts on different GPUs
- clip: computing the contrastive loss across devices
