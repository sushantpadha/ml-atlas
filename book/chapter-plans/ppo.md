---
title: "PPO"
part: 7
tier: standard
status: reviewed
map-parent: policy-gradients
question: "Why limit how far each policy update moves?"
essence: "PPO clips a probability-ratio objective to constrain overly large updates from sampled data."
graph-edges:
  needs: [policy-gradients]
  coveredBy: [policy-gradients]
  sameIdea:
    - { to: gradients, why: "A slope is only valid near the point where you measured it, so both limit the step." }
research:
  pack: false
  sources: [ppo, backtobasics, deepseekmath]
---

## Topics

- stale: Reusing a batch of samples
- ratio: The probability ratio and the clipped objective
- use: Evidence, cost and limits

## Old plan, to trim

Compare clipped and unclipped probability ratios. Keep reference-policy penalties separate.
