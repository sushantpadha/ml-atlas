---
title: "Scaling after Chinchilla"
part: 7
tier: standard
status: published
map-parent: chinchilla
question: "Why can the best training allocation differ from the best deployed model?"
essence: "A deployed model also costs compute for every token it processes, so at a fixed target loss a smaller model trained on more tokens has the lower total once enough tokens will be served. The extra tokens can come from further passes over the same text, each worth less than the one before."
graph-edges:
  needs: [chinchilla]
  coveredBy: [chinchilla]
  sameIdea:
    - { to: mobileclip, why: "Both pay compute before use and save it on every later use: a longer training run for a model that is cheaper to serve, and one teacher pass whose stored outputs serve every later epoch." }
research:
  pack: false
  sources: [beyondchinchilla, dataconstrained, llama3, llama]
---

## Topics

- bill: Training cost and serving cost
- math: The objective with inference (main result)
- wall: Limited data

## Left to other chapters

- chinchilla: the loss law, its fit and the compute-optimal split
- pretraining-data: how much text there is, and which of it is kept
- prefill-decode: why generating output tokens is limited by memory bandwidth
- algorithmic-progress: the fall over time in the compute needed for a fixed result
- test-time-compute: spending more computation on each answer
