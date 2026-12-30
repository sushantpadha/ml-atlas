---
title: "Grouped-query attention"
part: 3
tier: standard
status: reviewed
map-parent: mqa
question: "How can a model trade key-value cache size against the flexibility of many key-value heads?"
essence: "GQA shares each key-value head among a group of query heads."
graph-edges:
  needs: [mqa, heads]
  coveredBy: [kv-cache]
  fixes:
    - { to: mqa, why: "In the T5-XXL comparison, eight groups approached multi-head quality at inference speed close to MQA.", source: gqa }
research:
  pack: false
  sources: [gqa, mistral]
---

## Topics

- between: Key-value heads and cache size
- convert: Checkpoint conversion
- use: Inference trade-offs and head order

## Old plan, to trim

Count intermediate sharing groups between MQA and independent heads. MLA compresses differently.
