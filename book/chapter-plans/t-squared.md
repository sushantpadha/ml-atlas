---
title: "The squared temperature factor"
part: 5
tier: full
status: published
tour: true
map-parent: soft-labels
question: "Why do gradients shrink at high temperature?"
essence: "For fixed teacher and student logits and a temperature much larger than them, the gradient of the softened distillation loss falls as one over the temperature squared, so the loss is multiplied by the squared temperature. The factor removes only this leading dependence and does not set the balance with the loss on the true label."
graph-edges:
  needs: [soft-labels, chain, kl]
  coveredBy: [soft-labels]
  sameIdea:
    - { to: temperature, why: "Both divide logits by a temperature before a softmax, which puts a factor of one over the temperature in the gradient. Distillation softens the target as well, so at high temperature its gradient shrinks by that factor a second time." }
research:
  pack: false
  sources: [kd]
---

## Topics

- shrink: Gradient of the softened loss
- limit: The high-temperature limit (main result)
- numbers: Numerical check and low temperature

## Left to other chapters

- soft-labels: what a softened distribution carries and the error bound at finite temperature
- temperature: a single temperature on contrastive scores
- affinity: the fixed temperature in TinyCLIP's loss
- chain: the chain rule
