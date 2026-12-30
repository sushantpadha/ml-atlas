---
title: "The transformer MLP"
part: 3
tier: full
status: reviewed
tour: true
map-parent: attention
question: "What computation does a transformer perform on each token after attention mixes tokens?"
essence: "A shared two-layer nonlinear map transforms each token's features independently."
graph-edges:
  needs: [mlp, activations, shapes]
  coveredBy: [block]
  sameIdea:
    - { to: attention, why: "Both sum values by how well keys match. Here the keys are learned weights." }
    - { to: convolution, why: "A kernel of size one mixes channels at each position separately." }
research:
  pack: false
  sources: [transformer, ffnmemory, gelu]
---

## Topics

- gather: Nonlinear functions of one token
- bend: Exclusive or with two hidden units
- alone: Sharing the MLP across tokens
- memory: The key-value interpretation
- budget: Parameter count and arithmetic cost

## Old plan, to trim

Explain nonlinear feature mixing within a token. Attention mixes across tokens.
