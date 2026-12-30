---
title: "RNNs"
part: 2
tier: standard
status: planned
map-parent: word2vec
question: "How can a model process a sequence one item at a time?"
essence: "A recurrent network updates a hidden state from the current input and the previous state, with the same weights at every step, so it accepts sequences of any length. The gradient across many steps is a product of one Jacobian per step, which can shrink or grow exponentially with the distance."
graph-edges:
  needs: [mlp, backprop]
research:
  pack: false
  sources: [d2l, pascanu2012difficulty]
---

## Topics

- introduction: Sequences and the limit of a fixed window
- state: The recurrent update and its shared weights
- unrolling: Backpropagation through time
- products: Vanishing and exploding gradients across steps (main result)
- evidence: How far back trained networks learn to depend
- limits: Serial computation and a state of fixed size

## Left to other chapters

- backprop: gradients of shared weights, and the bias from truncating the backward sweep
- gradients: clipping a very large gradient
- gpt: the history of language models
- initialisation: gradient scale through layers with independent weights
- lstm: gates and an additive cell state
- state-space-models: linear recurrences that train in parallel
- linear-attention: attention rewritten as a recurrence
