---
title: "Distillation families"
part: 5
tier: full
status: published
tour: true
map-parent: soft-labels
question: "What can a student copy?"
essence: "A distilled student can copy the teacher's output probabilities, its hidden features or the relations between examples in a batch. The three losses differ in which changes of the student's features, such as a rotation, they cannot detect, and that difference does not say which gives better accuracy."
graph-edges:
  needs: [soft-labels]
  coveredBy: [soft-labels]
research:
  pack: false
  sources: [survey, fitnets, rkd]
---

## Topics

- what: Responses, features and relations
- rotate: Invariance under rotation (main result)
- choose: Choosing the invariances

## Left to other chapters

- soft-labels: matching output probabilities
- fitnets: matching features through a learned map
- relational: matching distances and angles between examples
- crd: telling matched teacher and student features from mismatched ones
- decoupled: reweighting the output loss
- sequence-kd: distilling outputs that are whole sequences
