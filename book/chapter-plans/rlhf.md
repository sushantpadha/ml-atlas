---
title: "RLHF"
part: 7
tier: standard
status: published
map-parent: ppo
question: "How can we train a model to give answers that people prefer, when no formula scores them?"
essence: "RLHF fits a reward to human comparisons and trains the model to raise it while paying for its KL divergence from a reference model, and the best policy is then the reference reweighted by the exponential of the reward divided by the price of that divergence. The reward is learned from a finite sample, so raising it far enough eventually lowers the quality it was meant to measure."
graph-edges:
  needs: [sft, reward-models, ppo]
  sameIdea:
    - { to: recipe, why: "Both are only as good as the loss. A learned reward pushed too far stops matching what people want." }
    - { to: reverse-kl, why: "The penalty is a KL from the policy to the reference, the direction that allows dropping modes." }
    - { to: temperature, why: "The best policy weights the reference by the exponential of the reward over the penalty's price, which plays the part of a temperature." }
research:
  pack: false
  sources: [instructgpt, overopt, dpo, christiano17, ziegler19, stiennon20]
---

## Topics

- assemble: The three-stage pipeline
- hack: Overoptimisation of the reward model
- leash: The KL-regularised objective (main result)

## Left to other chapters

- sft: training on demonstrations
- reward-models: the comparison likelihood and what it leaves undetermined
- ppo: the policy update
- dpo: fitting the policy to comparisons without sampling
- constitutional: a model in place of the human judge
- reverse-kl: what each direction of KL favours
