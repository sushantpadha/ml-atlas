---
title: "Data parallelism"
part: 6
tier: standard
status: reviewed
map-parent: collectives
question: "How can GPUs train on different examples while sharing one model?"
essence: "Each GPU computes local gradients and the group reduces them before a common update."
graph-edges:
  needs: [collectives, accumulation]
  coveredBy: [zero]
  sameIdea:
    - { to: arithmetic-intensity, why: "Each weight that crosses a wire must serve enough tokens." }
research:
  pack: false
  sources: [scaling-gpus, zero-paper, torchddp, megatron, goyal17, llama3]
---

## Topics

- same: Averaging gradients across GPUs
- tokens: Tokens per GPU needed to hide the all-reduce
- limits: Limits
- embedding-gather: Gradient averaging and embedding gathers

## Old plan, to trim

Average replica gradients and budget communication. ZeRO changes state ownership.
