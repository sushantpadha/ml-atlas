---
title: "Position information"
part: 3
tier: full
status: published
tour: true
map-parent: embeddings
question: "Why does attention need a way to distinguish token order?"
essence: "Without a mask or position information, reordering the tokens only reorders the outputs of self-attention, so order has to be supplied. Added sinusoidal vectors have dot products that depend only on their offset, but the attention scores of real tokens do not keep this property."
graph-edges:
  needs: [embeddings, attention]
  sameIdea:
    - { to: kernels, why: "The dot product of two wave rows is a kernel that depends on the offset alone." }
research:
  pack: true
  sources: [transformer, gpt1, bert, vit, rope]
---

## Topics

- bites: Order ambiguity in content-only attention
- shuffle: Permutation equivariance and causal masks (main result)
- stamp: Learned absolute position embeddings
- waves: Sinusoidal position encodings
- limits: Limits of additive position encodings

## Left to other chapters

- rope: building the offset into the score by rotating queries and keys
- block: the proof that a whole stack of blocks is permutation equivariant
- masks: the causal mask itself
- long-context: carrying a trained model to longer inputs
- vit: resizing the position table for a new image size
