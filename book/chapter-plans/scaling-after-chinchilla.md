---
title: "Scaling after Chinchilla"
part: 7
tier: standard
status: reviewed
map-parent: chinchilla
question: "Why can the best training allocation differ from the best deployed model?"
essence: "Inference demand, data limits and hardware costs change the objective beyond training loss at fixed compute."
graph-edges:
  needs: [chinchilla]
  coveredBy: [chinchilla]
  sameIdea:
    - { to: mobileclip, why: "Both accept more training work to get a model that is cheap to run." }
research:
  pack: false
  sources: [beyondchinchilla, dataconstrained, llama3, llama]
---

## Topics

- bill: Training cost and serving cost
- math: The objective with inference
- wall: Limited data

## Old plan, to trim

Add inference demand and limited data. Compare equal-loss alternatives.
