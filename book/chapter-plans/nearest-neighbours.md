---
title: "Nearest neighbours"
part: 1
tier: standard
status: reviewed
map-parent: kernels
question: "How can we predict without fitting model parameters?"
essence: "Use the labels or targets of the closest stored examples under a chosen distance."
graph-edges:
  needs: [dot]
  sameIdea:
    - { to: kernel-regression, why: "One fixes the number of voters and the other fixes the width of the window." }
research:
  pack: false
  sources: [bishop, coverhart, knnlm, esl, beyer99]
---

## Topics

- vote: The nearest neighbour rule
- history: From a vote to an error bound
- twice: The large-sample error
- distance: The choice of distance
- memory: An external memory for a language model
- cost: Cost and high dimensions

## Appendix

- appendix-proof: the nearest example converges to the query

## Old plan, to trim

Vary neighbourhood size at fixed distance. Metric-learning changes the distance.
