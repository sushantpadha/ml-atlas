---
title: "VGG"
part: 2
tier: short
status: planned
map-parent: alexnet
question: "What did repeated small convolutions buy VGG?"
essence: "Stacks of 3 by 3 convolutions increased receptive field and depth while keeping a simple architecture."
graph-edges:
  needs: [alexnet]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Compare stacked small filters by receptive field and count. Inception uses parallel scales.
