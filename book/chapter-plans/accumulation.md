---
title: "Gradient accumulation"
part: 6
tier: full
status: reviewed
tour: true
map-parent: null
question: "How can several microbatches make one optimiser update without adding CLIP negatives?"
essence: "If a batch loss is an average of per-example terms, the size-weighted sum of microbatch gradients taken at the same weights is the batch gradient, so one step can use a batch too large to hold at once. A loss that couples examples, such as CLIP's contrastive loss, breaks this."
graph-edges:
  needs: [sgd, gradients]
  coveredBy: [precision]
research:
  pack: false
  sources: [torchamp-examples, openclip, clip, tulu3, goyal17]
---

## Topics

- fit: Batch size and activation memory
- exact: Exactness of the accumulated gradient (main result)
- cost: Memory, time and gradient noise
- breaks: Losses that do not decompose

## Left to other chapters

- effective-batch: what a contrastive loss loses and how to recover it
- loss-scaling: one loss scale across the microbatches
- sgd: batch size and learning rate
- checkpointing: recomputing activations instead of splitting the batch
- data-parallel: splitting a batch across GPUs
