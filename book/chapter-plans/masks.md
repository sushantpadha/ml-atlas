---
title: "Causal and padding masks"
part: 3
tier: full
status: published
tour: true
map-parent: attention
question: "How do we prevent attention from reading future or padded positions?"
essence: "Adding minus infinity to the score of every key a query must not read, before the softmax, gives exactly the softmax over the allowed keys and passes no gradient to the hidden scores. This needs at least one allowed key for every query."
graph-edges:
  needs: [attention, softmax]
  coveredBy: [gpt]
  sameIdea:
    - { to: kernel-regression, why: "Leave-one-out error hides each example from its own prediction, and a causal mask hides each target from the row that predicts it." }
research:
  pack: false
  sources: [transformer, sdpa, torchmha]
---

## Topics

- leak: Target leakage and prefix training
- zero: Masking before softmax (main result)
- triangle: Combining causal and padding masks
- opposite: Library conventions and empty rows
- hold: Computational cost

## Left to other chapters

- gpt: why a whole network with masked layers reads only the past
- bert: hiding selected input tokens in place of the future
- attention: the softmax over keys
- sliding-window: masks that lower the cost when the kernel skips pairs
- kv-cache: reading past keys during generation
