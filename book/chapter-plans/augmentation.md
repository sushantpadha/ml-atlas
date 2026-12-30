---
title: "Data augmentation"
part: 2
tier: standard
status: planned
map-parent: regularisation
question: "How can known image invariances become extra training examples?"
essence: "Data augmentation trains on randomly transformed copies of each input while keeping its target. This tells the model which changes to ignore, and it is safe only for transformations that leave the correct answer unchanged."
graph-edges:
  needs: [generalisation]
  coveredBy: [representation]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Limited data and known invariances
- objective: The loss averaged over random transformations (main result)
- labels: Transformations that keep or change the target
- evidence: Measured gains in image recognition
- limits: Invariances that are unknown or wrong

## Left to other chapters

- representation: agreement between two views when there are no labels
- simclr: the crops and colour changes that define pairs
- patient: showing a teacher and a student the same view
- mobileclip: storing augmented views with the outputs of a teacher
- vit: how much augmentation and data a vision transformer needs
- regularisation: penalties and dropout
