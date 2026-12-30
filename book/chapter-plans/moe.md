---
title: "Mixture of experts"
part: 3
tier: standard
status: published
map-parent: transformer-mlp
question: "How can a model raise parameter count without using every parameter for each token?"
essence: "A router sends each token to a few of many expert MLPs, so stored weights can grow while arithmetic per token stays fixed. This needs tokens spread evenly over experts, and all weights must still be held in memory."
graph-edges:
  needs: [transformer-mlp, softmax]
  sameIdea:
    - { to: k-means, why: "A router sends each token to its best matching experts, as a point picks its centre." }
    - { to: trees, why: "A tree sends an input down one path. A router sends a token down a few learned ones." }
    - { to: sparse-attention, why: "Both spend compute on a chosen subset and skip the rest." }
    - { to: attention, why: "A router scores experts as a query scores keys, then keeps only the best few." }
  generalises:
    - { to: transformer-mlp, why: "With one expert, always chosen, the layer is an ordinary MLP. Routing each token to a few of many experts lets stored weights grow without the arithmetic per token.", source: sparsemoe }
research:
  pack: false
  sources: [mixtral, switch, sparsemoe, deepseekmoe]
---

## Topics

- idle: Conditional feed-forward computation
- route: Top-k routing (main result)
- balance: Load balancing and capacity
- bill: Parameter storage and routing behaviour

## Left to other chapters

- transformer-mlp: the MLP that each expert copies
- expert-parallel: placing experts on devices and exchanging tokens
- swiglu: the gated form of the hidden layer
