---
title: "Learnable masks"
part: 5
tier: full
status: published
tour: true
map-parent: structured
question: "Can training choose which channels survive?"
essence: "Give each head, channel or width coordinate a random gate that is zero with a probability set by a trained parameter, and train gates and weights together towards a target expected size. The number of units to cut in each group is then rounded to a whole number, so the final size can differ from the expected one."
graph-edges:
  needs: [structured, backprop]
  coveredBy: [structured]
research:
  pack: false
  sources: [concrete, tiny, repo]
---

## Topics

- together: Interactions between units
- gate: The hard-concrete gate (main result)
- count: The expected parameter count
- target: The size constraint
- cut: Compaction after training the gates

## Left to other chapters

- structured: slicing the matrices and why the compact model matches the gated one
- inheritance: how TinyCLIP uses the masks to start a smaller model
- backprop: how derivatives pass back through the network
- affinity: the distillation loss that the size penalty is added to
