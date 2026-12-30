---
title: "Attention and state space hybrids"
part: 3
tier: short
status: reviewed
map-parent: state-space-models
question: "Why mix attention layers with state space layers?"
essence: "Attention supplies direct content-based retrieval while state space layers carry history with bounded state size."
graph-edges:
  needs: [state-space-models, attention]
  coveredBy: [linear-attention]
research:
  pack: false
  sources: [jamba, nemotronh, mamba]
---

## Topics

- mix: KV cache size
- why: Retrieval and evaluation

## Old plan, to trim

Account for cache and state by layer type. Keep quality claims separate from byte counts.
