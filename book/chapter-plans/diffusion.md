---
title: "Diffusion models"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can a model generate data by reversing a noise process?"
essence: "A diffusion model adds Gaussian noise to data in small steps until almost none of the data is left, and trains a network to estimate the noise at each level. Applying this denoiser step by step turns pure noise into a new sample."
graph-edges:
  needs: [variance, backprop, gaussians]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Generation as repeated denoising
- forward: The Gaussian noising process and its closed form
- objective: Predicting the noise under squared error (main result)
- sampling: The reverse process from noise to data
- evidence: Sample quality against adversarial networks
- limits: The cost of many denoising steps

## Left to other chapters

- gaussians: the Gaussian density and its level sets
- masked-image: why squared error asks for the conditional mean
- autoencoders: reconstruction from damaged inputs
- vae: training on a lower bound of the likelihood
- gan: adversarial generation
