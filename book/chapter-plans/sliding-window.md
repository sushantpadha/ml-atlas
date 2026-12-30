---
title: "Sliding-window attention"
part: 3
tier: standard
status: reviewed
map-parent: attention
question: "How can attention cost grow linearly with a fixed context window?"
essence: "Each query reads only itself and a fixed number of positions just before it, so the number of scored pairs grows linearly with the length, if the kernel skips the rest. Stacked layers reach further, but a path between two positions does not guarantee that information survives along it."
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
- reach: Pair count and reach (main result)
- ring: Rolling key-value cache

## Left to other chapters

- masks: how excluded pairs are removed from the softmax, and their cost
- sparse-attention: adding distant pairs to a local window
- kv-cache: what the cache stores during decoding
- long-context: whether a model uses what it has read
