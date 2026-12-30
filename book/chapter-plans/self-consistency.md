---
title: "Self-consistency"
part: 7
tier: standard
status: reviewed
map-parent: chain-of-thought
question: "How can several reasoning samples improve a final answer?"
essence: "Sample multiple paths and aggregate their final answers when independent paths can converge."
graph-edges:
  needs: [chain-of-thought]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: bias-variance-tradeoff, why: "A vote removes scatter between samples and keeps a shared mistake." }
    - { to: monte-carlo, why: "The vote estimates a sum over all solutions by sampling some of them." }
research:
  pack: false
  sources: [selfconsistency, monkeys]
---

## Topics

- many: Aggregating sampled solutions
- vote: What the vote converges to
- share: Vote shares, cost and limits

## Old plan, to trim

Aggregate answers across samples. Verifiers introduces a learned selection rule.
