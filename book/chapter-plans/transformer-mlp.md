---
title: "The transformer MLP"
part: 3
tier: full
status: published
tour: true
map-parent: attention
question: "What computation does a transformer perform on each token after attention mixes tokens?"
essence: "After attention, the same two-layer network rewrites each token's row on its own, widening it, applying a nonlinear function and mapping it back. Without that function the two layers collapse into one affine map."
graph-edges:
  needs: [mlp, activations, shapes, attention]
  coveredBy: [block]
  sameIdea:
    - { to: attention, why: "Both sum values by how well keys match. Here the keys are learned weights." }
    - { to: convolution, why: "It is a convolution with a kernel of size one, which mixes channels at each position separately." }
research:
  pack: false
  sources: [transformer, ffnmemory, gelu]
---

## Topics

- gather: Nonlinear functions of one token
- bend: Exclusive or with two hidden units (main result)
- alone: Sharing the MLP across tokens
- memory: The key-value interpretation
- budget: Parameter count and arithmetic cost

## Left to other chapters

- block: what a stack without the MLP cannot compute, and the evidence on width
- activations: the choice of nonlinear function
- swiglu: the gated form of the hidden layer
- moe: sending each token to a few of many expert MLPs
