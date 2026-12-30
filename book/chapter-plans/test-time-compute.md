---
title: "Test-time compute"
part: 7
tier: standard
status: published
map-parent: search
question: "What can extra inference compute buy after training stops?"
essence: "With fixed weights, extra computation can go into longer reasoning, more samples or search. For independent samples, accuracy is the chance that a right answer was drawn times the chance that the selection rule then picks it, so no rule recovers an answer the model never produces."
graph-edges:
  needs: [self-consistency, verifiers]
  sameIdea:
    - { to: scaling-after-chinchilla, why: "Both trade work done once in training against work done for every answer." }
research:
  pack: false
  sources: [testtime, monkeys, gsm8k, selfconsistency, schaeffer-monkeys]
---

## Topics

- after: Computation after training
- where: Coverage over questions of mixed difficulty
- select: Choosing the answer (main result)
- budget: Dividing a budget
- effort-cost: Comparing effort settings
- trade: Test-time compute against a larger model

## Left to other chapters

- chain-of-thought: written steps as serial computation
- self-consistency: what a majority vote converges to
- verifiers: learned and exact checks
- search: branching over partial solutions
- scaling-after-chinchilla: choosing a model's size for its serving load
- o1-generation: published results of reasoning models
