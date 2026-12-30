---
title: "GANs"
part: 2
tier: short
status: planned
map-parent: null
question: "How can a generator learn to produce samples without a tractable likelihood?"
essence: "A generator learns against a discriminator that tries to distinguish generated samples from real ones."
graph-edges:
  needs: [mlp, backprop]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Distinguish generator and discriminator objectives. Compare adversarial training with reconstruction.
