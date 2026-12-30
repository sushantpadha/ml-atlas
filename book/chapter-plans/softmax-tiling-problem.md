---
title: "The softmax obstacle"
part: 6
tier: standard
status: reviewed
map-parent: attention-tiling
question: "Why can we not normalise each key tile independently?"
essence: "The denominator and maximum must cover all keys for each query row."
graph-edges:
  needs: [attention-tiling, softmax]
research:
  pack: false
  sources: [flash, online]
---

## Topics

- local: Softmax within a tile
- missing: The missing row total
- escapes: Two passes, stored scores and raw sums

## Old plan, to trim

Exhibit inconsistent local denominators. Online-softmax reconciles them.
