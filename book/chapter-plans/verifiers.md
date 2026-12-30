---
title: "Verifiers"
part: 7
tier: standard
status: published
map-parent: chain-of-thought
question: "How can a system choose among candidate solutions?"
essence: "A verifier scores or checks candidate solutions apart from the model that proposed them, so a system can draw many and keep one. The chance that a right one is among them rises with their number, but a fallible learned verifier can become less likely to pick it, because more samples include more that fool it."
graph-edges:
  needs: [gpt]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: logistic, why: "A verifier predicts the chance that a solution is right, trained with the same loss." }
    - { to: reward-models, why: "A learned verifier is a reward model trained on right and wrong instead of better and worse." }
    - { to: bayes, why: "How far to trust an accepted answer depends on how rare right answers were." }
    - { to: self-consistency, why: "Both draw many solutions and keep one. A vote counts final answers, and a verifier judges each solution." }
research:
  pack: false
  sources: [gsm8k, monkeys, huang-selfcorrect]
---

## Topics

- spot: Selecting among candidates
- trap: The effect of the number of candidates (main result)
- kinds: What a verifier certifies

## Left to other chapters

- self-consistency: choosing by majority vote
- process-rewards: scoring each step
- reward-models: scores learned from preferences
- test-time-compute: coverage over a benchmark and budgets
- rlvr: training on exact checks
