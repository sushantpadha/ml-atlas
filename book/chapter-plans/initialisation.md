---
title: "Initialisation and variance"
part: 2
tier: full
status: published
tour: true
map-parent: activations
question: "Why can a deep network fail before its first update?"
essence: "In a wide random network, backpropagation changes the mean squared gradient by a factor at each layer, so any factor other than one compounds exponentially with depth. Initialisation chooses the weight variance that makes the factor one, two over the number of inputs for ReLU without bias, which controls the average over random networks and not the spread around it."
graph-edges:
  needs: [mlp, activations, backprop, variance]
research:
  pack: true
  sources: [glorot10, he15, poole16, schoenholz17, pennington17, haninnica, resnet, deesmith]
---

## Topics

- introduction: Introduction and history
- symmetry: Symmetry and random weights
- linear: Variance propagation in linear layers
- activations: Activation functions
- mean-field: The mean-field recursion and criticality (main result)
- finite-width: Finite width and the spectrum of the Jacobian
- residual: Residual connections
- normalisation: Normalisation
- evidence: Evidence
- limits: Limits and open questions

## Appendix

- appendix-correlation: The correlation map
- appendix-orthogonal: Orthogonal weights
- appendix-convolution: Convolutional fan counts
- appendix-fluctuation: The general fluctuation theorem
- appendix-scaling: Learning rates and width

## Left to other chapters

- activations: saturation along one path and units that die
- backprop: how the gradients are computed
- residual: the identity path and changes to the shortcut
- batchnorm: why batch normalisation helps training
- layernorm: the backward pass and invariances of a normalisation
- block: signal scale in a pre-LN transformer
- ntk: the kernel of an infinitely wide network
