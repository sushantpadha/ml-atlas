---
title: "Search over reasoning"
part: 7
tier: standard
status: reviewed
map-parent: verifiers
question: "How can a model explore alternatives before answering?"
essence: "Generate candidate steps or solutions, score them, and expand promising branches under a compute budget."
graph-edges:
  needs: [verifiers, process-rewards]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: decoding, why: "Both keep several partial answers and extend the promising ones." }
    - { to: process-rewards, why: "A score for a partial solution decides which branch gets more work." }
research:
  pack: false
  sources: [tot, testtime, r1]
---

## Topics

- corner: Irreversible early steps
- tree: Beam search over partial solutions
- limits: Judge errors and when to search

## Old plan, to trim

Follow competing partial solutions under a node budget. Test-time-compute compares allocations.
