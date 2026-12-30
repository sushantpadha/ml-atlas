---
title: "Lottery tickets"
part: 5
tier: short
status: published
map-parent: magnitude
question: "Does initialisation matter after pruning?"
essence: "In small networks for MNIST and CIFAR-10, the weights that survive magnitude pruning train faster and to higher accuracy from their original starting values than from a new random draw. In larger networks the advantage disappears unless the weights are reset to their values from early in training."
graph-edges:
  needs: [magnitude, initialisation]
  coveredBy: [structured]
research:
  pack: false
  sources: [lottery]
---

## Topics

- puzzle: Sparse structure and starting values
- reset: The reset experiment
- result: Evidence and limits (main result)

## Left to other chapters

- magnitude: the pruning rule that picks the mask
- initialisation: how the starting weights are drawn and why their scale matters
- structured: whether inherited weights beat fresh ones when whole units are cut
