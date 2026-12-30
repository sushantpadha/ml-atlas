---
title: "AlexNet and the 2012 shift"
part: 2
tier: full
status: planned
map-parent: convolution
question: "Why did AlexNet outperform earlier ImageNet systems in 2012?"
essence: "AlexNet, a convolutional network with ReLU units, was trained on GPUs with augmentation and dropout on 1.2 million labelled images. An average of seven such networks, two pretrained on more images, won the 2012 ImageNet competition by a wide margin. Architecture, data and computing speed all changed at once, so the competition result alone does not say how much each one contributed."
graph-edges:
  needs: [convolution, activations, sgd]
research:
  pack: false
  sources: [d2l, alexnet]
---

## Topics

- introduction: ImageNet and hand-designed features before 2012
- network: Five convolutional and three fully connected layers
- relu: Rectified units and the speed of training
- gpus: Training split across two GPUs
- overfit: Augmentation and dropout against overfitting
- result: The 2012 competition result and the ablations (main result)
- limits: What one result does not separate

## Left to other chapters

- convolution: the convolutional layer itself
- activations: saturation and the choice of nonlinearity
- regularisation: dropout in general
- augmentation: label-preserving transformations in general
- training-compute: the count of its arithmetic operations
- compute-milestones: what later jumps in compute changed
- algorithmic-progress: the compute needed to reach its accuracy later
