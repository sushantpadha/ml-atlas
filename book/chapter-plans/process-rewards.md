---
title: "Process rewards"
part: 7
tier: standard
status: reviewed
map-parent: verifiers
question: "What changes when feedback scores intermediate steps?"
essence: "A process reward model evaluates partial reasoning steps rather than only final answers."
graph-edges:
  needs: [verifiers]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: policy-gradients, why: "Step scores say which tokens earned the reward, which one final number cannot." }
research:
  pack: false
  sources: [verifystep, shepherd, r1, uesato22]
---

## Topics

- lucky: Correct answers from incorrect reasoning
- lines: Scoring each step
- labels: Sources of step labels

## Old plan, to trim

Score intermediate steps and test aggregation. Search uses scores for expansion.
