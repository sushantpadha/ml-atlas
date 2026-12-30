---
title: "Lottery tickets"
part: 5
tier: short
status: reviewed
map-parent: magnitude
question: "Does initialisation matter after pruning?"
essence: "Reset surviving weights and compare their training with a fresh random start."
graph-edges:
  needs: [magnitude, initialisation]
  coveredBy: [redundancy]
research:
  pack: false
  sources: [lottery]
---

## Topics

- puzzle: Sparse structure and starting values
- reset: The reset experiment
- result: Evidence and limits

## Old plan, to trim

**Core.** A successful sparse model may owe its performance to the surviving weights' original values. Reset the same mask to two different initialisations to isolate that dependence.

**Form.** Light. Design a paired reset control.

**Math.** Save initial weights w0. After each train and magnitude-prune round reset survivors to m times w0 elementwise and restart optimisation. Compare an independent draw under the identical mask and schedule. Pruning fraction p of survivors for r rounds leaves approximately (1-p)^r, up to rounding. Track steps to a fixed validation target and held-out accuracy.

**Resources.** [lottery](https://arxiv.org/pdf/1803.03635) p. 2 sec. 1 numbered procedure and Fig. 1, p. 4 sec. 2 Fig. 3 and random reinitialisation paragraph for controls.

**Figures.** Draw the fork after mask discovery with shared mask and distinct seeds.

**Boundaries.** Recall initialisation as a random draw. Unlike magnitude's fine-tuning, both arms discard trained values. Include the cost of finding the mask.
