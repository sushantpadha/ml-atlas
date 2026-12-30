---
title: "Data augmentation"
part: 2
tier: standard
status: planned
map-parent: regularisation
question: "How can known image invariances become extra training examples?"
essence: "Label-preserving transformations expose a model to variations it should treat alike."
graph-edges:
  needs: [generalisation, regularisation]
  coveredBy: [representation]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Name transformations that preserve a target and cases that break it. SimCLR uses them to define pairs.
