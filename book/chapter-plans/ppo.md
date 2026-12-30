---
title: "PPO"
part: 7
tier: standard
status: published
map-parent: policy-gradients
question: "How can one batch of samples be used for several policy updates?"
essence: "PPO takes several steps on one batch by weighting each sample with the ratio of its new to its old probability, and drops a sample's gradient once that ratio has moved a set distance the way its advantage favours. This removes an incentive but does not bound how far the policy moves, and for pretrained language models with small learning rates the clip may rarely act."
graph-edges:
  needs: [policy-gradients]
  sameIdea:
    - { to: gradients, why: "A gradient is only right near the point where it was measured. PPO meets the same limit with samples, and stops crediting one once its probability has moved a set distance." }
research:
  pack: false
  sources: [ppo, backtobasics, deepseekmath, schulman2015high, schulman2015trust]
---

## Topics

- stale: Reusing a batch of samples
- ratio: The probability ratio and the clipped objective (main result)
- use: Evidence, cost and limits

## Left to other chapters

- policy-gradients: the estimator and its baselines
- grpo: a group average in place of the critic
- rlhf: the penalty for distance from a reference model
