---
title: "Weight inheritance"
part: 5
tier: full
status: reviewed
tour: true
map-parent: structured
question: "Must the smaller tower start from scratch?"
essence: "A student that is a cut-down copy of its teacher can start from the teacher's weights at the positions it keeps, chosen by a fixed rule or by trained gates. The copy does not compute the teacher's function and needs further training, and a cut on the residual stream must be the same throughout an encoder."
graph-edges:
  needs: [learned-masks, affinity]
  coveredBy: [affinity]
  sameIdea:
    - { to: gqa, why: "Both start a smaller model from a trained larger one and train it a little further." }
research:
  pack: false
  sources: [tiny, tiny-supp, repo]
---

## Topics

- problem: Initialising from the teacher
- manual: Fixed selection rules (main result)
- automatic: Learned selection
- limits: Effects of slicing

## Left to other chapters

- learned-masks: training the gates that choose what to keep
- structured: when slicing matrices equals switching units off
- affinity: the distillation loss that repairs the copy
- stages: cutting the model in several steps
- paper: the loss, starting weights and schedule read side by side
