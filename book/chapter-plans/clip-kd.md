---
title: "Comparing CLIP distillation methods"
part: 5
tier: full
status: published
tour: true
map-parent: affinity
question: "How can we tell which loss helped?"
essence: "Among single losses, TinyCLIP finds matching image-text distributions best and CLIP-KD finds regression onto the teacher's embeddings best, but TinyCLIP never tested that regression, and the two differ in starting weights, data and budget. A ranking of distillation losses holds for the recipe it was measured in, and crossing the starting weights with the loss would test whether it carries over."
graph-edges:
  needs: [affinity, metrics]
  coveredBy: [affinity]
  sameIdea:
    - { to: fitnets, why: "CLIP-KD's feature distillation regresses the student's embedding onto the teacher's, as FitNets does for a hidden layer. Both need a learned map when the widths differ." }
research:
  pack: false
  sources: [clipkd, tiny]
---

## Topics

- problem: Two rankings of the losses
- losses: Distribution and feature losses
- table: The CLIP-KD comparison
- design: A factorial design (main result)

## Left to other chapters

- affinity: the distribution loss and when it matches exactly
- fitnets: matching features through a learned map
- crd: the binary-critic loss with the same initials
- inheritance: starting a student from teacher weights
- paper: the loss, starting weights and schedule read side by side
- experiment: a two-arm comparison that fits on a laptop
