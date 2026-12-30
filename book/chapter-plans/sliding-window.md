---
title: "Sliding-window attention"
part: 3
tier: standard
status: reviewed
map-parent: attention
question: "How can attention cost grow linearly with a fixed context window?"
essence: "Each query attends only to nearby positions, limiting interactions to a fixed window per token."
graph-edges:
  needs: [attention, masks]
  coveredBy: [kv-cache, linear-attention]
  sameIdea:
    - { to: convolution, why: "Both look nearby and stack layers to see further." }
research:
  pack: false
  sources: [mistral, longformer]
---

## Topics

- far: The causal window
- reach: Pair count and reach
- ring: Rolling key-value cache

## Old plan, to trim

Trace reachable positions across layers. Sparse-attention adds distant links.
