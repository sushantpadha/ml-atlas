---
title: "Regularisation"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can a high-capacity network fit training data without relying on brittle details?"
essence: "Regularisation changes training so solutions that generalise better become more likely."
graph-edges:
  needs: [generalisation, mlp]
  coveredBy: [generalisation]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Connect training constraints to held-out error. Augmentation changes the data distribution.
