---
title: "Supervised fine-tuning"
part: 7
tier: standard
status: published
map-parent: null
question: "What does a model learn from demonstration responses?"
essence: "Supervised fine-tuning continues training a pretrained language model on chosen conversations with the next-token loss, counted only on the response tokens. With token costs summed over the data, the best fit of an expressive enough model reproduces the mix of responses in the data, weak ones included, and the loss never says that one response is better than another."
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
- mask: The masked log loss (main result)
- little: Data requirements and limits

## Left to other chapters

- gpt: the next-token loss and pretraining
- reward-models: learning a score from comparisons
- rlhf: training the model towards higher scores
- lora: fine-tuning with fewer trainable numbers
- sequence-kd: demonstrations written by a larger model
