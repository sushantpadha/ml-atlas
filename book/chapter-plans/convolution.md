---
title: "Convolution"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can one image feature detector work at every location?"
essence: "A convolutional layer computes each output from a small window of the input, with one set of weights used at every position. The number of weights therefore depends on the window and the channels and not on the size of the image."
graph-edges:
  needs: [matmul, shapes]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Local feature detectors and their history
- layer: Windows, channels and shared weights (main result)
- shape: Output shape under padding and stride
- cost: Parameter and operation counts, and kernels of size one
- reach: Pooling and the growth of the receptive field
- limits: Limits of locality and weight sharing

## Left to other chapters

- vit: translation equivariance, and convolution as a limit of self-attention
- backprop: the backward rule of a convolution
- initialisation: fan-in and fan-out of a convolutional layer
- lenet: the first networks built from these layers
