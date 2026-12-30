---
title: "FlashAttention backward"
part: 6
tier: standard
status: reviewed
map-parent: flashattention
question: "How can backward use less saved activation memory?"
essence: "Save compact row statistics and recompute score tiles during backward instead of storing attention probabilities."
graph-edges:
  needs: [flashattention, checkpointing]
  sameIdea:
    - { to: softmax, why: "The gradient of a softmax row subtracts the row's weighted average." }
research:
  pack: false
  sources: [flash, flash2]
---

## Topics

- again: The weights in the backward pass
- derive: A gradient that is a sum over blocks
- price: Cost of recomputation
- share: Blocks that share an output

## Old plan, to trim

Recover probabilities from saved row statistics. Relate recomputation to checkpointing.
