---
title: "Algorithmic progress"
part: 7
tier: standard
status: reviewed
map-parent: training-compute
question: "Can the same capability require less compute over time?"
essence: "Algorithmic progress is the fall over time in the compute needed to reach a fixed score on a fixed test, estimated for language modelling as a halving about every eight months from 2012 to 2023. The rate depends on the task and score held fixed, includes changes in data and is hard to separate from the effect of scale."
graph-edges:
  needs: [training-compute]
  coveredBy: [training-compute]
  sameIdea:
    - { to: patient, why: "A small model trained by a larger one looks efficient because the teacher's compute is not counted." }
research:
  pack: false
  sources: [efficiency, algoprogress, epochtrends]
---

## Topics

- again: Compute needed for a fixed result
- shift: A better recipe as a shift of the loss curve (main result)
- doubt: Why the rate is hard to measure

## Left to other chapters

- training-compute: estimating compute and its growth
- flops-dollar: what an operation costs on newer chips
- compute-milestones: comparing systems that differ in compute and in recipe
- kaplan-scaling: the laws for loss against compute
- patient: distilling over a very long schedule
