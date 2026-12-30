---
title: "LeNet"
part: 2
tier: short
status: planned
map-parent: convolution
question: "What did early convolutional networks combine for image recognition?"
essence: "LeNet-5 alternates convolutional layers with subsampling and feeds the result to a small classifier, and gradient descent trains the convolutional layers together with it on images of handwritten digits. Its features are therefore learned from pixels instead of designed by hand."
graph-edges:
  needs: [convolution, mlp]
research:
  pack: false
  sources: [d2l, visionlecun98]
---

## Topics

- introduction: Digit recognition before learned features
- network: Convolution, subsampling and classifier in LeNet-5 (main result)
- evidence: Error on handwritten digits and the reading of cheques
- limits: What small images of single characters did not test

## Left to other chapters

- convolution: the layer, its output shape and pooling
- backprop: how the gradients of all layers are computed
- alexnet: the same design with far more data and computing power
