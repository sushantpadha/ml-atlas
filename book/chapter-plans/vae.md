---
title: "VAEs"
part: 2
tier: short
status: planned
map-parent: autoencoders
question: "How can an autoencoder generate new samples from a usable latent space?"
essence: "A VAE trains a probabilistic encoder and decoder with reconstruction and latent regularisation terms."
graph-edges:
  needs: [autoencoders, variance]
  sameIdea:
    - { to: em, why: "Both raise a lower bound on the likelihood of data with a hidden cause." }
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Separate reconstruction and prior matching. Recall KL and explain stochastic latent sampling.
