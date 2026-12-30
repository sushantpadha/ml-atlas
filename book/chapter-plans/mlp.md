---
title: "MLPs as learned features"
part: 2
tier: full
status: published
tour: true
map-parent: null
question: "Why add hidden layers to a linear model?"
essence: "A multilayer perceptron alternates learned affine maps with a fixed nonlinear function applied to each entry, so its last affine map reads features that were learned with it. Without the nonlinearity the whole stack is one affine map, which cannot compute exclusive or."
graph-edges:
  needs: [matmul, shapes, linear]
  sameIdea:
    - { to: ntk, why: "A very wide network under one scaling trains like a kernel method and learns no features." }
    - { to: kernels, why: "A kernel fixes the features in advance. A network learns them." }
research:
  pack: true
  sources: [bishop, murphy, dlbook]
---

## Topics

- features: From fixed features to learned features
- affine: Composition of affine maps
- hidden: XOR with two hidden features (main result)
- limits: What width and depth guarantee

## Left to other chapters

- backprop: computing the gradient that training follows
- activations: saturation and the choice of nonlinearity
- initialisation: the scale of the weights at the first step
- kernels: features that are fixed before training
- ntk: very wide networks whose features stay where they started
- transformer-mlp: one MLP shared across the tokens of a transformer
