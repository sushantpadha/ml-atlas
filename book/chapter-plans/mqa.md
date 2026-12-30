---
title: "Multi-query attention"
part: 3
tier: standard
status: reviewed
map-parent: heads
question: "How can decoding use less key-value cache memory?"
essence: "MQA shares one key head and one value head across all query heads."
graph-edges:
  needs: [heads, attention]
  coveredBy: [kv-cache]
  tradesOff:
    - { to: heads, why: "Sharing one key-value head reduces cache size by the query-head count at fixed head width.", source: mqa }
research:
  pack: false
  sources: [mqa]
---

## Topics

- wait: Key-value cache during decoding
- share: Shared key and value projections
- price: Measured speed and quality

## Old plan, to trim

Share keys and values across query heads. KV-cache measures storage.
