---
title: "Inception"
part: 2
tier: short
status: planned
map-parent: alexnet
question: "How can a network process several visual scales without an uncontrolled parameter count?"
essence: "An Inception module applies filters of several sizes to the same input in parallel and concatenates their outputs. Convolutions of size one first reduce the number of channels, which keeps the cost of the larger filters under control."
graph-edges:
  needs: [alexnet]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Features at several scales in one image
- module: Parallel filters and the concatenated output
- bottleneck: Channel reduction by convolutions of size one (main result)
- evidence: The 2014 ImageNet result of GoogLeNet
- limits: Hand-chosen branches and later variants

## Left to other chapters

- convolution: counting the weights and operations of a layer
- vgg: the single sequential stack of small filters
- alexnet: the earlier ImageNet network
- residual: skip connections around a module
