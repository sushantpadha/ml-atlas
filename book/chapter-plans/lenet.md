---
title: "LeNet"
part: 2
tier: short
status: planned
map-parent: convolution
question: "What did early convolutional networks combine for image recognition?"
essence: "LeNet alternates convolutional layers with subsampling and ends in a classifier, and gradient descent trains all of them together on images of handwritten digits. Its features are therefore learned from pixels instead of designed by hand."
graph-edges:
  needs: [convolution, mlp]
research:
  pack: false
  sources: [d2l]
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
