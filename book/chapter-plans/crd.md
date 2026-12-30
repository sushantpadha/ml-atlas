---
title: "Contrastive representation distillation"
part: 5
tier: standard
status: published
map-parent: families
question: "How can the student identify its teacher counterpart?"
essence: "Contrastive representation distillation trains a critic, here a classifier of pairs, to tell whether a teacher feature and a student feature come from the same input, and trains the student to make that easy. The critic's score bounds the mutual information between the two features from below, though always loosely, so the loss needs no shared coordinates."
graph-edges:
  needs: [soft-labels]
  sameIdea:
    - { to: infonce, why: "Both score pairs to tell matched features from independently drawn ones, and the best score depends on how much more often a pair occurs matched than by chance. InfoNCE picks the match out of a list, while CRD asks yes or no of each pair on its own." }
  fixes:
    - { to: fitnets, why: "A regressor from a narrow student still has to predict every teacher coordinate, and a linear one reaches no more directions than the student has channels. CRD only asks whether two features come from the same input." }
research:
  pack: false
  sources: [crd, crd-code, clipkd]
---

## Topics

- basis: Matching without coordinates
- pairs: The matched-pair classification problem
- optimum: The optimal critic
- student: A lower bound on mutual information (main result)
- critic: A critic built from two projections
- bank: The memory bank
- limits: Evidence and limits

## Left to other chapters

- infonce: choosing the match from a list of candidates
- fitnets: matching features through a learned map
- soft-labels: matching output probabilities
- clip-kd: contrastive relational distillation, which shares the initials
