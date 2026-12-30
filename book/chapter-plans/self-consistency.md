---
title: "Self-consistency"
part: 7
tier: standard
status: published
map-parent: chain-of-thought
question: "How can several reasoning samples improve a final answer?"
essence: "Self-consistency samples several solutions to one question and returns the most frequent final answer, which converges to the model's likeliest answer if one is strictly the likeliest. It therefore helps when that answer is correct, and makes the error more certain when it is not."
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
- vote: What the vote converges to (main result)
- share: Vote shares, cost and limits

## Left to other chapters

- chain-of-thought: why written steps help
- verifiers: choosing by a learned or exact check
- test-time-compute: dividing a compute budget
- monte-carlo: estimating a sum by sampling
