---
title: "Emergent abilities debate"
part: 7
tier: standard
status: reviewed
map-parent: contamination
question: "Does a sudden benchmark jump prove a sudden change in capability?"
essence: "A thresholded metric can look abrupt even when an underlying score improves smoothly. Test with multiple metrics."
graph-edges:
  needs: [contamination]
  coveredBy: [evaluation]
  sameIdea:
    - { to: metrics, why: "The choice of metric decides whether a steady gain looks steady." }
research:
  pack: false
  sources: [emergent, mirage, gpt3]
---

## Topics

- jump: Abrupt scaling curves
- grade: One model under two metrics
- fair: What the metric argument leaves open

## Old plan, to trim

Apply different graders to smooth improvement. Evaluation owns metric design.
