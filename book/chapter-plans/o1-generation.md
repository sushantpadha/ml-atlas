---
title: "The o1 generation"
part: 7
tier: standard
status: reviewed
map-parent: test-time-compute
question: "What changed when reasoning time became a visible model capability?"
essence: "Reasoning-focused systems used additional inference computation and training to improve multi-step tasks. Public details vary by system."
graph-edges:
  needs: [test-time-compute, rlvr]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: self-consistency, why: "The vote of 64 samples is the same method on top of a trained reasoner." }
research:
  pack: false
  sources: [o1, arco3, r1]
---

## Topics

- shift: Reasoning length as a trained behaviour
- known: Published results and undisclosed recipe
- price: The cost of the last points of accuracy

## Old plan, to trim

Separate reported training, voting and selection gains. Flag undisclosed recipe details.
