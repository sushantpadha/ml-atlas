---
title: "Emergent abilities debate"
part: 7
tier: standard
status: reviewed
map-parent: contamination
question: "Does a sudden benchmark jump prove a sudden change in capability?"
essence: "If each token of an answer is right independently with probability p, a score that requires every token is p raised to the answer length, so it can stay near zero and then jump while p improves smoothly. This explains many reported emergent abilities, but it does not show that every one comes from the scoring rule."
graph-edges:
  needs: [kaplan-scaling]
  coveredBy: [evaluation]
  sameIdea:
    - { to: metrics, why: "Top-1 accuracy credits an example only when the right class scores highest, so scores that improve smoothly can leave it unchanged and then move it at once." }
research:
  pack: false
  sources: [emergent, mirage, gpt3]
---

## Topics

- jump: Abrupt scaling curves
- grade: One model under two metrics (main result)
- fair: What the metric argument leaves open

## Left to other chapters

- kaplan-scaling: power laws for loss against size, data and compute
- evaluation: protocols and the standard error of a score
- metrics: top-1 accuracy and recall at K
- compute-milestones: crediting a new result to more compute
