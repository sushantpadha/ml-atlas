---
title: "Policy gradients"
part: 7
tier: full
status: published
map-parent: reward-models
question: "How can we raise the expected reward when the response is sampled and the score has no derivative?"
essence: "The gradient of the expected reward equals the expected product of the reward and the gradient of the sampled response's log probability, so it needs samples and scores but no derivative of the reward. Subtracting a baseline that does not depend on the sampled response leaves this expectation unchanged and can cut the variance greatly, provided the samples come from the current model."
graph-edges:
  needs: [gradients, monte-carlo, gpt]
  sameIdea:
    - { to: bias-variance-tradeoff, why: "Both split an estimate's error into a systematic part and a scatter. A baseline removes scatter from the policy gradient and adds no bias." }
    - { to: sft, why: "A policy gradient step is fine-tuning on your own samples, weighted by how good they were." }
    - { to: mle, why: "Both follow the gradient of a log probability. Here each term carries a weight that can be negative." }
research:
  pack: false
  sources: [backtobasics, ppo]
---

## Topics

- wall: Rewards on sampled responses
- three: The score-function estimator (main result)
- baseline: Baselines and variance
- hold: Interpretation and limits

## Left to other chapters

- ppo: reusing one batch for several steps
- grpo: the group average as a baseline
- rlhf: the penalty for distance from a reference model
- rlvr: rewards computed by a program
- process-rewards: scoring single steps
- reward-models: learning the score from comparisons
