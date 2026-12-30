---
title: "Inception"
part: 2
tier: short
status: planned
map-parent: alexnet
question: "How can a network process several visual scales without an uncontrolled parameter count?"
essence: "Inception combines parallel filter paths and uses 1 by 1 projections to control channel cost."
graph-edges:
  needs: [alexnet]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Follow parallel branches and bottlenecks. Contrast VGG's sequential stack.
