---
title: "Multi-query attention"
part: 3
tier: standard
status: reviewed
map-parent: heads
question: "How can decoding use less key-value cache memory?"
essence: "Multi-query attention keeps a query projection per head but lets all heads read one shared key and value projection. At fixed head width this divides the key-value cache by the number of heads, which speeds token-by-token decoding far more than training."
graph-edges:
  needs: [heads, attention]
  coveredBy: [kv-cache]
  tradesOff:
    - { to: heads, why: "One shared key and value head divides the cache by the number of query heads, and in the original experiments quality was slightly worse. All heads must then read the same key and value features.", source: mqa }
research:
  pack: false
  sources: [mqa]
---

## Topics

- wait: Key-value cache during decoding
- share: Shared key and value projections (main result)
- price: Measured speed and quality

## Left to other chapters

- heads: separate heads and what they buy
- gqa: sharing a key-value head among a group of query heads
- mla: caching a compressed latent in place of keys and values
- kv-cache: what the cache stores and the bandwidth bound on decoding
