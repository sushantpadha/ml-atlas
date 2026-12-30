---
title: "GRPO"
part: 7
tier: full
status: published
map-parent: rlvr
question: "How can policy updates use several responses to one prompt?"
essence: "GRPO samples several responses to a prompt and takes each reward minus the group mean, divided by the group's standard deviation, as its advantage, so it needs no critic, a network trained to predict the reward. At the sampling policy and with summed token scores, subtracting the mean of G rewards only scales the expected gradient by (G-1)/G, while dividing by the spread or by response length changes what is optimised."
graph-edges:
  needs: [rlhf, rlvr]
  sameIdea:
    - { to: ppo, why: "The same clipped ratio, with the group's average in place of a critic." }
    - { to: batchnorm, why: "Both subtract a mean and divide by a spread computed from the current group." }
research:
  pack: false
  sources: [deepseekmath, drgrpo, backtobasics, r1]
---

## Topics

- critic: A baseline without a critic
- group: Group-relative advantages
- honest: Is the group mean a valid baseline? (main result)
- length: Length normalisation and practical limits

## Left to other chapters

- policy-gradients: the score-function estimator and baselines
- ppo: the clipped probability ratio
- rlvr: program rewards and how often a group is mixed
- rlhf: the penalty for distance from a reference model
- r1-generation: the training stages of R1
