---
title: "RL on verifiable rewards"
part: 7
tier: standard
status: reviewed
map-parent: policy-gradients
question: "When can an objective checker replace human preference labels?"
essence: "Tasks with checkable answers can supply rewards from exact tests or programmatic verification."
graph-edges:
  needs: [policy-gradients, verifiers]
  coveredBy: [grpo]
  sameIdea:
    - { to: em, why: "Sampling solutions and training on the correct ones guesses a hidden working and refits." }
    - { to: reward-models, why: "A program takes the place of the learned score." }
research:
  pack: false
  sources: [tulu3, r1, monitoring, dapo, yue-rlvr]
---

## Topics

- machine: Rewards computed by a program
- mixed: The probability of a mixed group
- holes: Errors of the checker
- scope: What a rising reward establishes

## Old plan, to trim

Turn a checkable outcome into a reward. Distinguish verification from learned preferences.
