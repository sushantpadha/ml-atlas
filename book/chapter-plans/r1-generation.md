---
title: "The R1 generation"
part: 7
tier: standard
status: reviewed
map-parent: o1-generation
question: "What did open reasoning-model reports make easier to study?"
essence: "DeepSeek-R1 showed openly that reinforcement learning with rule-checked rewards on a strong pretrained model can raise mathematics accuracy greatly, while its answers grow long and revisit earlier steps. The release gives weights and a description but no training data or code, and one success does not show that other ingredients are useless."
graph-edges:
  needs: [grpo]
  coveredBy: [grpo]
  sameIdea:
    - { to: traces, why: "Reasoning written by R1 became training data for much smaller models." }
    - { to: o1-generation, why: "Both are models trained by reinforcement learning to reason at length. R1 published its reward and update rule, and o1 did not." }
research:
  pack: false
  sources: [r1, s1, deepseekv3, drgrpo]
---

## Topics

- open: The published recipe (main result)
- grow: Length and self-checking during training
- spread: Distillation and independent tests

## Left to other chapters

- grpo: the update rule
- rlvr: rewards computed by a program
- o1-generation: OpenAI's earlier reasoning model
- traces: training on reasoning traces
- reasoning-after-r1: controls on reasoning length
