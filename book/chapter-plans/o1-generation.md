---
title: "The o1 generation"
part: 7
tier: standard
status: reviewed
map-parent: test-time-compute
question: "What changed when reasoning time became a visible model capability?"
essence: "OpenAI reported that o1, trained by reinforcement learning to reason at length, improved with both more training and more thinking, but did not disclose its size, reward or data. Choosing among more samples raised scores at steeply rising cost: halving a later model's error on one puzzle test took about 170 times the tokens."
graph-edges:
  needs: [test-time-compute]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: self-consistency, why: "The vote of 64 samples is the same method on top of a trained reasoner." }
research:
  pack: false
  sources: [o1, arco3, r1]
---

## Topics

- shift: Reasoning length as a trained behaviour
- known: Published results and undisclosed recipe (main result)
- price: The cost of the last points of accuracy

## Left to other chapters

- test-time-compute: coverage, selection and budgets
- self-consistency: voting over samples
- verifiers: choosing by a learned score
- r1-generation: a published training recipe
- chain-of-thought: whether written reasons are faithful
