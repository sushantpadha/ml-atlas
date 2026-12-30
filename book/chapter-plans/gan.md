---
title: "GANs"
part: 2
tier: short
status: planned
map-parent: null
question: "How can a generator learn to produce samples without a tractable likelihood?"
essence: "A generative adversarial network trains a generator to fool a discriminator that learns to tell its samples from real ones, without ever computing the likelihood of a sample. Against the best possible discriminator, the original objective is the Jensen-Shannon divergence between the real and the generated distributions, up to a constant factor and shift."
graph-edges:
  needs: [mlp, backprop, logistic, kl]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Generation without a likelihood
- game: The generator and discriminator objectives
- optimum: The optimal discriminator and the divergence it measures (main result)
- training: Weak gradients, mode collapse and other losses
- evidence: Sample quality and how it is judged
- limits: Unstable training and missing likelihoods

## Left to other chapters

- logistic: fitting a two-class classifier by log loss
- kl: the KL divergence and its two directions
- softmax: noise-contrastive estimation, which also learns by telling data from noise
- autoencoders: training by reconstruction
- vae: training on a lower bound of the likelihood
- diffusion: generation by repeated denoising
