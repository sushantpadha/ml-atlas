---
title: "Supervised fine-tuning"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "What does a model learn from demonstration responses?"
essence: "SFT maximises the likelihood of selected responses under prompts."
graph-edges:
  needs: [gpt]
  coveredBy: [rlhf]
  sameIdea:
    - { to: sequence-kd, why: "If a larger model wrote the demonstrations, the same loss is sequence distillation." }
research:
  pack: false
  sources: [instructgpt, lima, newfacts]
---

## Topics

- continue: Continuation and instruction following
- mask: The masked log loss
- little: Data requirements and limits

## Old plan, to trim

Mask conversation targets for supervised updates. GPT supplies token likelihoods.
