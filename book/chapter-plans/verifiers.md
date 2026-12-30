---
title: "Verifiers"
part: 7
tier: standard
status: reviewed
map-parent: chain-of-thought
question: "How can a system choose among candidate solutions?"
essence: "A verifier scores or checks candidate answers separately from the model that proposed them."
graph-edges:
  needs: [chain-of-thought]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: logistic, why: "A verifier predicts the chance that a solution is right, trained with the same loss." }
    - { to: reward-models, why: "A learned verifier is a reward model trained on right and wrong instead of better and worse." }
    - { to: bayes, why: "How far to trust an accepted answer depends on how rare right answers were." }
research:
  pack: false
  sources: [gsm8k, monkeys, huang-selfcorrect]
---

## Topics

- spot: Selecting among candidates
- trap: The effect of the number of candidates
- kinds: What a verifier certifies

## Old plan, to trim

Separate candidate coverage from ranking accuracy. Process-rewards changes the scoring unit.
