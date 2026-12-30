---
title: "VAEs"
part: 2
tier: short
status: planned
map-parent: autoencoders
question: "How can an autoencoder generate new samples from a usable latent space?"
essence: "A variational autoencoder models data as decoded from a random code with a fixed prior, and trains the decoder and an encoder that guesses the code by raising one lower bound on the log likelihood. The bound is a reconstruction term minus the divergence of each guessed code distribution from the prior, and new samples come from decoding draws from the prior."
graph-edges:
  needs: [autoencoders, kl, em, gaussians]
  sameIdea:
    - { to: em, why: "Both raise a lower bound on the likelihood of data with a hidden cause." }
research:
  pack: false
  sources: [d2l, kingma-welling]
---

## Topics

- introduction: Sampling from the code of an autoencoder
- bound: Reconstruction and divergence from the prior (main result)
- reparameterisation: Gradients through a sampled code
- evidence: Samples and likelihood bounds in practice
- limits: Blurred samples and unused code dimensions

## Left to other chapters

- autoencoders: the deterministic encoder and decoder
- em: why raising a lower bound raises the likelihood
- kl: the divergence between Gaussians
- gan: generation trained by a discriminator
- diffusion: generation by repeated denoising
