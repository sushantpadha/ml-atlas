---
title: "Gradient accumulation"
part: 6
tier: full
status: reviewed
tour: true
map-parent: null
question: "How can several microbatches make one optimiser update without adding CLIP negatives?"
essence: "Sum or average microbatch gradients before stepping. Separate contrastive losses still see only their own negatives."
graph-edges:
  needs: [sgd, gradients]
  coveredBy: [precision]
research:
  pack: false
  sources: [torchamp-examples, openclip, clip, tulu3, goyal17]
---

## Topics

- fit: Batch size and activation memory
- exact: Exactness of the accumulated gradient
- cost: Memory, time and gradient noise
- breaks: Losses that do not decompose

## Old plan, to trim

Weight microbatch gradients by example count. Effective-batch tests coupled losses.
