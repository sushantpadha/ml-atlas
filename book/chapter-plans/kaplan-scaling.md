---
title: "Kaplan scaling laws"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "How did early language model studies relate loss to model size, data and compute?"
essence: "Empirical power laws described loss trends over the studied ranges and suggested compute allocations."
graph-edges:
  needs: [pretraining-data]
  coveredBy: [chinchilla]
  sameIdea:
    - { to: least-squares, why: "A power law is a straight line after taking logs of both axes, so least squares fits it." }
research:
  pack: false
  sources: [kaplan, gpt3, hestness, henighan]
---

## Topics

- line: Power laws in language model loss
- ten: The three exponents
- split: Allocating a compute budget
- limits: Where the laws stop

## Old plan, to trim

Fit loss against resources. Chinchilla revisits allocation at fixed compute.
