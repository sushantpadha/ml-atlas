---
title: "Learning rate warmup"
part: 0
tier: full
status: reviewed
tour: true
map-parent: sgd
question: "Why begin training below the planned learning rate?"
essence: "Warmup raises the rate over early steps while optimizer statistics and activations settle."
graph-edges:
  needs: [sgd]
  coveredBy: [adam]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Large steps at the start of training
- schedule: The linear ramp and its cost
- large-batch: Large-batch SGD
- adam-steps: The first Adam steps
- explanations: Accounts of why the ramp helps

## Old plan, to trim

Describe the initial learning-rate ramp. Decay covers the later schedule.
