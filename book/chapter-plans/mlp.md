---
title: "MLPs as learned features"
part: 2
tier: full
status: reviewed
tour: true
map-parent: null
question: "Why add hidden layers to a linear model?"
essence: "Nonlinear hidden layers learn features that a single linear map cannot express."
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
- hidden: XOR with two hidden features
- limits: What width and depth guarantee

## Old plan, to trim

Compose affine maps and nonlinearities. Transformer-mlp shares one such map across positions.
