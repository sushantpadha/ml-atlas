---
title: "Multi-head latent attention"
part: 3
tier: short
status: reviewed
map-parent: gqa
question: "How can attention store a compressed key-value representation during decoding?"
essence: "Multi-head latent attention caches one short vector per token and lets each head derive its keys and values from it by learned matrices, scoring against the vector directly. This shrinks the cache many times at the cost of more arithmetic per cached token."
graph-edges:
  needs: [heads, attention, rope]
  coveredBy: [kv-cache]
  sameIdea:
    - { to: pca, why: "Both keep a short code per item and rebuild a larger vector from it by a linear map." }
    - { to: low-rank, why: "Keys and values pass through one narrow summary, which bounds their rank." }
  tradesOff:
    - { to: gqa, why: "MLA caches a latent per token that is smaller than the keys and values of eight groups, and multiplies the arithmetic per cached token by about four." }
research:
  pack: false
  sources: [deepseekv2]
---

## Topics

- latent: A shared latent for keys and values
- absorb: Regrouping the score (main result)
- evidence: Evidence and limits

## Left to other chapters

- mqa: one key-value head shared by all query heads
- gqa: key-value heads shared within groups
- rope: rotary position encoding
- kv-cache: what the cache stores and how large it is
- low-rank: the best approximation of a matrix at a given rank
- bandwidth: the bound that memory traffic puts on speed
