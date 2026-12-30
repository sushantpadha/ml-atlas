---
title: "Multi-head latent attention"
part: 3
tier: short
status: reviewed
map-parent: gqa
question: "How can attention store a compressed key-value representation during decoding?"
essence: "MLA caches a lower-dimensional latent state and reconstructs head-specific key and value information when needed."
graph-edges:
  needs: [gqa, attention]
  coveredBy: [kv-cache]
  sameIdea:
    - { to: pca, why: "A short summary per token from which larger rows are rebuilt." }
    - { to: low-rank, why: "Keys and values pass through one narrow summary, which bounds their rank." }
  tradesOff:
    - { to: gqa, why: "Low-rank latent compression shrinks the KV cache further than GQA at the cost of extra projection math during attention.", source: deepseekv2 }
research:
  pack: false
  sources: [deepseekv2]
---

## Topics

- latent: A shared latent for keys and values
- absorb: Regrouping the score
- evidence: Evidence and limits

## Old plan, to trim

Factor the cached representation and reconstruct scores. Separate latent width from GQA groups.
