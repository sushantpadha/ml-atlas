---
title: "Curvature and conditioning"
part: 0
tier: standard
status: planned
map-parent: chain
question: "Why can one learning rate work in one direction but fail in another?"
essence: "Unequal curvature makes gradient steps oscillate along steep directions and crawl along flat ones."
graph-edges:
  needs: [gradients, chain]
  coveredBy: [gradients]
research:
  pack: false
  sources: [mml]
---

## Old plan, to trim

Compare directional bending and conditioning. Momentum treats oscillating iterates.
