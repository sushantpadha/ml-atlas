---
title: "KL divergence"
part: 0
tier: full
status: published
tour: true
map-parent: cross-entropy
question: "How much extra log loss does q incur relative to p?"
essence: "The KL divergence from p to q is the extra log loss that the forecast q pays on average when outcomes follow p. It is zero only when the two laws agree and cannot grow when both pass through the same random map, but it is not symmetric and is not a distance."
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
- processing: The data processing inequality (main result)
- pinsker: Pinsker's inequality
- gaussians: Gaussian and nearby laws
- limits: Limits

## Left to other chapters

- entropy: entropy and its chain rule
- cross-entropy: the log loss, its decomposition and the direction of fitting
- mle: the Fisher information as the local form of the divergence
- reverse-kl: what each direction of fitting favours in a small model
- sequence-kd: distillation over whole strings
- em: the lower bound on a likelihood with hidden variables
