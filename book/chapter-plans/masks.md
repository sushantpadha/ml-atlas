---
title: "Causal and padding masks"
part: 3
tier: full
status: reviewed
tour: true
map-parent: attention
question: "How do we prevent attention from reading future or padded positions?"
essence: "Set forbidden logits to minus infinity before softmax so their weights are zero in every nonempty row."
graph-edges:
  needs: [attention, softmax]
  coveredBy: [gpt]
  sameIdea:
    - { to: kernel-regression, why: "Both hide an example from itself so that training asks an honest question." }
research:
  pack: false
  sources: [transformer, sdpa, torchmha]
---

## Topics

- leak: Target leakage and prefix training
- zero: Masking before softmax
- triangle: Combining causal and padding masks
- opposite: Library conventions and empty rows
- hold: Computational cost

## Old plan, to trim

Exclude forbidden keys before normalisation. GPT uses causal visibility.
