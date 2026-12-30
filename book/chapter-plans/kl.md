---
title: "KL divergence"
part: 0
tier: full
status: reviewed
tour: true
map-parent: cross-entropy
question: "How much extra log loss does q incur relative to p?"
essence: "KL divergence is cross-entropy of p against q minus entropy of p."
graph-edges:
  needs: [cross-entropy, entropy]
  coveredBy: [cross-entropy]
research:
  pack: false
  sources: [polyanskiy-wu, bishop, kingma-welling]
---

## Topics

- excess: The excess log loss
- separation: Asymmetry and support
- chain: The chain rule
- processing: The data processing inequality
- pinsker: Pinsker's inequality
- gaussians: Gaussian and nearby laws
- limits: Limits

## Old plan, to trim

Derive the directed excess and support condition. Reverse-kl compares constrained fits.
