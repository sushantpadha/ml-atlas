---
title: "Activations and saturation"
part: 2
tier: full
status: reviewed
tour: true
map-parent: mlp
question: "Why does an MLP need nonlinear activations, and when do they block learning?"
essence: "Activations make composed layers nonlinear. Saturated units have small derivatives and pass little gradient backward."
graph-edges:
  needs: [mlp, gradients]
  coveredBy: [initialisation]
  sameIdea:
    - { to: lasso, why: "The threshold is a ReLU with a negative offset, applied to both signs." }
research:
  pack: false
  sources: [lecun98b, glorot10, glorot11, gelu, he15, murphy]
---

## Topics

- introduction: Introduction and history
- derivative: The derivative along a path
- dead: Dead units
- choice: Choice of activation
- limits: Limits and open questions

## Old plan, to trim

Compare saturation and active regions. Initialisation controls starting input scales.
