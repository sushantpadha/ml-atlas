---
title: "The softmax obstacle"
part: 6
tier: standard
status: reviewed
map-parent: attention-tiling
question: "Why can we not normalise each key tile independently?"
essence: "A softmax taken within one tile of keys gives the right ratios between its weights but the wrong total, because a row's weights are divided by a sum over all its keys. Combining tiles by their own softmax outputs therefore needs the row total, which is known only after the last tile."
graph-edges:
  needs: [attention-tiling, softmax]
  coveredBy: [flashattention]
research:
  pack: false
  sources: [flash, online]
---

## Topics

- local: Softmax within a tile
- missing: The missing row total (main result)
- escapes: Two passes, stored scores and raw sums

## Left to other chapters

- attention-tiling: computing attention products in blocks
- online-softmax: the recurrence that rescales as the maximum rises
- softmax: the function and its shift invariance
- flashattention: the full tiled algorithm
