---
title: "What compute jumps enabled"
part: 7
tier: standard
status: reviewed
map-parent: algorithmic-progress
question: "How can we link a compute jump to a new result?"
essence: "A new system usually differs from an older one in data, architecture, recipe and test as well as in compute, so the gap between their scores does not measure what compute did. It does so only for two runs in which nothing else that affects the score changed, and then only for that setup."
graph-edges:
  needs: [training-compute]
  coveredBy: [training-compute]
  sameIdea:
    - { to: alexnet, why: "AlexNet brought more labelled data and faster chips together, the kind of change that makes a gain hard to credit to compute." }
    - { to: algorithmic-progress, why: "Both hold one thing fixed to measure another. There the score is fixed and compute is measured, and here the setup must be fixed to credit a score to compute." }
research:
  pack: false
  sources: [alexnet, gpt3, chinchilla, gpt4, patterson, epochgrowth, algoprogress]
---

## Topics

- claim: Confounded comparisons between milestones (main result)
- parts: Decomposing a compute ratio
- clean: Controlled comparisons

## Left to other chapters

- training-compute: how the compute of each system is estimated
- algorithmic-progress: the compute needed for a fixed result, and its fall over time
- chinchilla: Gopher against Chinchilla at equal compute
- emergence: jumps made by the scoring rule
- kaplan-scaling: predicting a large model's loss from small runs
