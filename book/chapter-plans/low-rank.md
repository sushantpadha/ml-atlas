---
title: "Low-rank approximation"
part: 0
tier: standard
status: planned
map-parent: svd
question: "How can we store an approximate matrix with fewer numbers?"
essence: "Keep the largest singular values and their vectors to get the best rank-k approximation in Frobenius norm."
graph-edges:
  needs: [svd]
research:
  pack: false
  sources: [mml]
---

## Old plan, to trim

Trade discarded directions for storage. LoRA restricts an update instead of approximating the base.
