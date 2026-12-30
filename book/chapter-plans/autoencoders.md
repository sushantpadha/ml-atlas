---
title: "Autoencoders"
part: 2
tier: short
status: planned
map-parent: null
question: "How can a model learn a compact representation without class labels?"
essence: "An autoencoder trains an encoder and a decoder to reconstruct each input through a restricted code, such as one with fewer numbers than the input. With linear maps, biases, squared error and a smaller code, the best reconstruction projects the data onto the subspace that principal component analysis finds."
graph-edges:
  needs: [mlp, backprop, pca]
  sameIdea:
    - { to: pca, why: "With a linear encoder and decoder, biases and squared error, the best reconstruction projects the data onto the subspace of the leading principal components. The weights span that subspace but need not be the components.", source: bishop }
research:
  pack: false
  sources: [d2l, bishop, dae]
---

## Topics

- introduction: Reconstruction as a training signal
- code: Encoder, code and decoder
- linear: Linear autoencoders and the principal subspace (main result)
- denoising: Reconstruction from damaged inputs
- limits: What a low reconstruction error does not show

## Left to other chapters

- pca: the principal subspace and why it is optimal
- masked-image: reconstructing hidden image patches
- bert: predicting masked tokens of text
- interpretability: sparse codes longer than the input
- vae: a probabilistic code that can be sampled
