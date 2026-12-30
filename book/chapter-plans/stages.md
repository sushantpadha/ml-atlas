---
title: "Progressive compression"
part: 5
tier: full
status: reviewed
tour: true
map-parent: inheritance
question: "Why shrink a model in stages?"
essence: "Progressive compression removes weights in several cuts and distils after each from the original teacher, starting every stage from the weights of the last. In TinyCLIP's ablation two stages beat one by 2 points at equal epochs, but the two-stage run also computed more, so no advantage at equal cost is shown."
graph-edges:
  needs: [inheritance]
  coveredBy: [affinity]
research:
  pack: false
  sources: [tiny, tiny-supp, repo]
---

## Topics

- problem: Large single cuts
- schedule: Stages, checkpoints and teachers (main result)
- cost: Comparison at equal cost
- released: Differences between the released scripts and the paper

## Left to other chapters

- inheritance: which weights to copy at one cut
- affinity: the distillation loss and its frozen teacher
- learned-masks: training the gates before a cut
- paper: the loss, starting weights and schedule read side by side
- repository: tracing a released launch script into its loss
