---
title: "Training compute by year"
part: 7
tier: standard
status: published
map-parent: null
question: "How can we estimate the compute of a training run when its developer does not publish it?"
essence: "Training compute is the number of arithmetic operations a training run performs, which lets runs on different hardware be compared. When unpublished it is estimated from active weights times training tokens, or from chips, time, peak speed and the share of the peak achieved, and neither estimate says what the model can do."
graph-edges:
  needs: [kaplan-scaling]
  sameIdea:
    - { to: kaplan-scaling, why: "The same count of six operations per weight per token is the horizontal axis of a scaling law." }
research:
  pack: false
  sources: [computetrends, patterson, gpt3, epochgrowth, epochtrends, epochconfidence, llama3, llamacard, h100, alexnet]
---

## Topics

- count: Definition and history
- two: Two estimates of one number (main result)
- time: Growth over time

## Left to other chapters

- kaplan-scaling: why a dense transformer costs six operations per weight per token
- flops-dollar: what the operations cost in money
- power: the energy and power of a run
- algorithmic-progress: the compute needed for a fixed result
- compute-milestones: crediting a new result to more compute
- chinchilla: splitting a budget between model size and data
