---
title: "What compute jumps enabled"
part: 7
tier: standard
status: reviewed
map-parent: algorithmic-progress
question: "How can we link a compute jump to a new result?"
essence: "Compare dated systems and evaluations while separating compute effects from data and algorithm changes."
graph-edges:
  needs: [training-compute, algorithmic-progress]
  coveredBy: [training-compute]
  sameIdea:
    - { to: alexnet, why: "The first large jump, where data and faster chips arrived together." }
research:
  pack: false
  sources: [alexnet, gpt3, chinchilla, gpt4, patterson, epochgrowth, algoprogress]
---

## Topics

- claim: Confounded comparisons between milestones
- parts: Decomposing a compute ratio
- clean: Controlled comparisons

## Old plan, to trim

Label the provenance of historical estimates. Separate measured and inferred budgets.
