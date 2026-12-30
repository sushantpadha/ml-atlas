---
title: "Power and energy"
part: 7
tier: standard
status: reviewed
map-parent: training-compute
question: "What physical costs accompany more accelerator FLOPs?"
essence: "Training energy depends on device power, run duration and supporting infrastructure."
graph-edges:
  needs: [training-compute]
  coveredBy: [training-compute]
  sameIdea:
    - { to: bandwidth, why: "Moving data costs time and energy, so chips that wait still draw power." }
research:
  pack: false
  sources: [patterson, gpt3, llama3, llamacard, epochpower, epochtrends, trainingcost, dgx, eia]
---

## Topics

- watts: Energy of a training run
- factors: The energy equation and the growth of power
- limits: Power capacity, energy cost and what a figure includes

## Old plan, to trim

Integrate power over runtime. Training-compute alone cannot supply energy.
