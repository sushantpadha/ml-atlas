---
title: "Word2vec"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can word vectors encode context from raw text?"
essence: "Predicting nearby words or their contexts trains embeddings that reflect co-occurrence patterns."
graph-edges:
  needs: [matmul, sgd]
  coveredBy: [embeddings]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Learn word vectors by context prediction. Embeddings covers lookup mechanics.
