---
title: "Residual connections"
part: 2
tier: full
status: reviewed
tour: true
map-parent: mlp
question: "How can a deep stack keep an easy path for signals and gradients?"
essence: "A residual block adds its input to a learned update, so identity behavior remains available."
graph-edges:
  needs: [mlp, backprop]
  coveredBy: [initialisation]
  sameIdea:
    - { to: boosting, why: "Both add corrections to a running sum. A network trains all of them together." }
  fixes:
    - { to: initialisation, why: "Skip connections give gradients an additive identity path so very deep networks remain trainable even with imperfect scale." }
research:
  pack: false
  sources: [resnet, preact, highway, veit16, xiao18]
---

## Topics

- introduction: Introduction and history
- paths: The identity path
- shortcut: Changing the shortcut
- limits: Limits and open questions

## Old plan, to trim

Track identity and learned paths through addition. Block places normalisation around them.
