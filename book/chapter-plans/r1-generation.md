---
title: "The R1 generation"
part: 7
tier: standard
status: reviewed
map-parent: o1-generation
question: "What did open reasoning-model reports make easier to study?"
essence: "Published recipes and weights exposed parts of the reasoning training and distillation pipeline for independent inspection."
graph-edges:
  needs: [o1-generation, grpo]
  coveredBy: [grpo]
  sameIdea:
    - { to: traces, why: "Reasoning written by R1 became training data for much smaller models." }
research:
  pack: false
  sources: [r1, s1, deepseekv3, drgrpo]
---

## Topics

- open: The published recipe
- grow: Length and self-checking during training
- spread: Distillation and independent tests

## Old plan, to trim

Trace documented reinforcement and distillation stages. GRPO supplies the update rule.
