---
title: "Residual connections"
part: 2
tier: full
status: published
tour: true
map-parent: mlp
question: "How can a deep stack keep an easy path for signals and gradients?"
essence: "A residual block returns its input plus the output of a small network, so a zero network gives the identity and the gradient has a direct term that no weight matrix multiplies. The gradient stays bounded if the Jacobian of every such network has norm of order one over the depth, while large corrections can cancel the direct term or make the gradient grow exponentially with depth."
graph-edges:
  needs: [mlp, backprop]
  coveredBy: [initialisation]
  sameIdea:
    - { to: boosting, why: "Both add corrections to a running sum. A network trains all of them together." }
  fixes:
    - { to: initialisation, why: "A plain stack compounds an error in the gain of its layers exponentially with depth. With a skip around each branch, and branches scaled by about one over the square root of their number, such an error changes a constant factor instead." }
research:
  pack: false
  sources: [resnet, preact, highway, veit16, xiao18]
---

## Topics

- introduction: Introduction and history
- paths: The identity path (main result)
- shortcut: Changing the shortcut
- limits: Limits and open questions

## Left to other chapters

- initialisation: how the signal grows over many blocks and how to scale the branches
- block: where layer norm sits relative to the addition
- boosting: adding corrections that are fitted one at a time
- backprop: adding the contributions of a value that is used twice
- lstm: gated addition in a recurrent state
