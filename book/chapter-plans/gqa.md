---
title: "Grouped-query attention"
part: 3
tier: standard
status: reviewed
map-parent: mqa
question: "How can a model trade key-value cache size against the flexibility of many key-value heads?"
essence: "Grouped-query attention splits the query heads into groups and gives each group one key and value head, so the cache scales with the number of groups. A trained multi-head model can be converted by averaging each group's key and value projections and training briefly."
graph-edges:
  needs: [mqa, heads]
  coveredBy: [kv-cache]
  fixes:
    - { to: mqa, why: "MQA can lose quality and train unstably. In the T5-XXL comparison, eight groups came close to multi-head quality at nearly the speed of MQA.", source: gqa }
research:
  pack: false
  sources: [gqa, mistral]
---

## Topics

- between: Key-value heads and cache size
- convert: Checkpoint conversion (main result)
- use: Inference trade-offs and head order

## Left to other chapters

- mqa: one key-value head shared by all query heads
- kv-cache: what the cache stores and the bandwidth bound on decoding
- mla: caching a compressed latent in place of keys and values
- heads: separate heads and what they buy
