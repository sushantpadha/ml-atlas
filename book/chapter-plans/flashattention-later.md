---
title: "After FlashAttention-3"
part: 6
tier: short
status: reviewed
map-parent: flashattention-3
question: "How should later attention kernels be compared?"
essence: "Compare exactness, supported masks and head sizes, memory traffic, hardware targets, and measured speed on the intended workload."
graph-edges:
  needs: [flashattention-3]
research:
  pack: false
  sources: [flash4, flash3, gpu]
---

## Topics

- tilt: Which unit limits a tile
- compare: Comparing attention kernels

## Old plan, to trim

Recalculate bottlenecks for newer hardware. Keep version-specific claims dated.
