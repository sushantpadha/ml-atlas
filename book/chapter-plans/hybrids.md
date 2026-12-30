---
title: "Attention and state space hybrids"
part: 3
tier: short
status: reviewed
map-parent: state-space-models
question: "Why mix attention layers with state space layers?"
essence: "A hybrid keeps full attention in a few layers and fixed-size state space layers in the rest, so its cache shrinks in proportion while some layers can still look up any earlier token. The saving is a constant factor, and the cache still grows with the text."
graph-edges:
  needs: [state-space-models, attention]
  coveredBy: [linear-attention]
research:
  pack: false
  sources: [jamba, nemotronh, mamba]
---

## Topics

- mix: KV cache size (main result)
- why: Retrieval and evaluation

## Left to other chapters

- state-space-models: the state update and the limit of a finite state
- sliding-window: attention restricted to recent positions
- kv-cache: the size of the cache
- long-context: whether a model uses what it has read
