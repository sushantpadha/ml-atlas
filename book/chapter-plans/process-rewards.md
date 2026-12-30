---
title: "Process rewards"
part: 7
tier: standard
status: reviewed
map-parent: verifiers
question: "What changes when feedback scores intermediate steps?"
essence: "A process reward model scores each step of a solution and so locates errors, and the product of the scores estimates the chance that every step is right when each score assumes the earlier steps are. Its labels are costly from people or only approximate when generated automatically, and it is no exact check."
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
- lines: Scoring each step (main result)
- labels: Sources of step labels

## Left to other chapters

- verifiers: scoring a finished solution
- search: using partial scores to decide where to branch
- rlvr: exact checks on final answers
- self-consistency: choosing by majority vote
- policy-gradients: one reward spread over all tokens
