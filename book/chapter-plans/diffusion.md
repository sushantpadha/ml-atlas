---
title: "Diffusion models"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can a model generate data by reversing a noise process?"
essence: "A denoiser learns to remove noise at successive levels so decoder-sampling can turn noise into data."
graph-edges:
  needs: [variance, backprop]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Relate successive corruption to learned denoising. Keep generation steps distinct from GAN training.
