---
title: "FlashAttention backward"
part: 6
tier: standard
status: reviewed
map-parent: flashattention
question: "How can backward use less saved activation memory?"
essence: "FlashAttention's backward pass saves one log normaliser per query and rebuilds the attention weights block by block from Q and K. The one term that couples a whole row equals an inner product of the output row and its gradient, so every gradient is a sum over blocks and no N by N matrix is stored."
graph-edges:
  needs: [flashattention]
  coveredBy: [flashattention]
  sameIdea:
    - { to: checkpointing, why: "Both recompute in the backward pass what the forward pass did not keep: layer activations there, blocks of attention weights here." }
    - { to: softmax, why: "Both differentiate a softmax over a row, which couples its entries through one weighted average; here that average comes from the stored output." }
research:
  pack: false
  sources: [flash, flash2]
---

## Topics

- again: The weights in the backward pass
- derive: A gradient that is a sum over blocks (main result)
- price: Cost of recomputation
- share: Blocks that share an output

## Left to other chapters

- flashattention: the forward kernel
- online-softmax: how the row maximum and mass are formed
- checkpointing: recomputing activations between layers
- flashattention-2: assigning blocks in the backward pass
- softmax: the derivative of a softmax
