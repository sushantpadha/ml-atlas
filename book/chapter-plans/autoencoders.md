---
title: "Autoencoders"
part: 2
tier: short
status: planned
map-parent: null
question: "How can a model learn a compact representation without class labels?"
essence: "An encoder compresses an input and a decoder reconstructs it from the code."
graph-edges:
  needs: [mlp, backprop]
  sameIdea:
    - { to: pca, why: "A linear autoencoder with squared error ends in the sheet that PCA finds." }
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Relate reconstruction to bottleneck capacity. VAE imposes a latent distribution.
