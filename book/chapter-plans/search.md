---
title: "Search over reasoning"
part: 7
tier: standard
status: reviewed
map-parent: verifiers
question: "How can a model explore alternatives before answering?"
essence: "Search keeps several partial solutions, asks a judge which can still succeed and spends more computation on those. With a perfect judge and independent steps drawing b proposals at each step succeeds at least as often as b independent full attempts, but a judge that passes bad steps sets a ceiling that more proposals cannot raise."
graph-edges:
  needs: [chain-of-thought]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: decoding, why: "Both keep several partial answers and extend the promising ones." }
    - { to: process-rewards, why: "A score for a partial solution decides which branch gets more work." }
    - { to: verifiers, why: "Both choose with a fallible judge, and a stronger search finds more of its mistakes. A verifier judges finished solutions and search judges partial ones." }
research:
  pack: false
  sources: [tot, testtime, r1]
---

## Topics

- corner: Irreversible early steps
- tree: Beam search over partial solutions (main result)
- limits: Judge errors and when to search

## Left to other chapters

- verifiers: judging finished solutions
- process-rewards: training a judge of steps
- decoding: beam search by the model's own probability
- self-consistency: voting over independent chains
- r1-generation: revision learned within one chain
- test-time-compute: dividing a compute budget
