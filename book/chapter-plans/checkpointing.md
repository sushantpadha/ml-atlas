---
title: "Activation checkpointing"
part: 6
tier: full
status: reviewed
tour: true
map-parent: memory
question: "How can training retain fewer intermediate activations?"
essence: "Save selected boundaries and recompute omitted activations during backward to trade compute for memory."
graph-edges:
  needs: [backprop, memory]
  coveredBy: [backprop, precision]
research:
  pack: false
  sources: [sublinear, scaling-transformer, torchcheckpoint, gruslys-bptt]
---

## Topics

- kept: Why training keeps activations
- segments: Groups of layers
- blocks: Where to cut a transformer
- limits: Conditions and limits

## Old plan, to trim

Trade saved activations for recomputation. Flashattention-backward uses the same idea per tile.
