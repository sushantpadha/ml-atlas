---
title: "Layer norm"
part: 2
tier: full
status: reviewed
tour: true
map-parent: residual
question: "How can each token control its own feature scale without batch statistics?"
essence: "Layer norm subtracts the mean of one token's features, divides by their standard deviation and applies a learned gain and offset. No statistic is shared between tokens or examples, so a token is normalised the same way alone or in a batch, during training and after it."
graph-edges:
  needs: [mlp, variance, backprop]
  coveredBy: [batchnorm]
  tradesOff:
    - { to: batchnorm, why: "Layer norm takes its statistics within one example, so its output does not depend on the rest of the batch. In its convolutional form a ResNet-50 trained on ImageNet with 32 images per GPU was less accurate than with batch norm, 25.3 against 23.6 percent error.", source: groupnorm }
research:
  pack: false
  sources: [layernorm, transformer, groupnorm, zhu-nonorm, dong-rank, santurkar18]
---

## Topics

- introduction: Introduction and history
- axis: The axis of normalisation (main result)
- backward: The backward pass
- invariance: Invariances
- stream: Symmetry of the pre-LN transformer
- values: Effect on activation values
- evidence: Evidence and limits

## Left to other chapters

- batchnorm: statistics taken over a batch, and the effective step size
- rmsnorm: dividing without subtracting the mean
- block: where the norm sits and what that does to training
- initialisation: exploding gradients in plain normalised stacks
