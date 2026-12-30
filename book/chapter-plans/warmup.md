---
title: "Learning rate warmup"
part: 0
tier: full
status: published
tour: true
map-parent: sgd
question: "Why begin training below the planned learning rate?"
essence: "Warmup raises the step size from a small value to its planned value over the first steps, because a rate that is safe later can do damage at the start, both in large batch SGD and under Adam. Several explanations have evidence, none is established, and the length of the ramp is chosen by experiment or by a rule of thumb."
graph-edges:
  needs: [sgd, adam]
  coveredBy: [adam]
research:
  pack: false
  sources: [goyal17, transformer, mayarats19, gilmer21, radam, prenorm, kosson24, porian]
---

## Topics

- introduction: Large steps at the start of training
- schedule: The linear ramp and its cost
- large-batch: Large-batch SGD
- adam-steps: The first Adam steps
- explanations: Accounts of why the ramp helps (main result)

## Left to other chapters

- sgd: scaling the learning rate with the batch size
- adam: the moment estimates and the bound on one step
- decay: the schedule after the ramp
- adamw: weight decay outside the adaptive step
- curvature: the largest stable step on a quadratic
- block: normalisation placements that train without warmup
- chinchilla: warmup as a source of error in scaling law fits
