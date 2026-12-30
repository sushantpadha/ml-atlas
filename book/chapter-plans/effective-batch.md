---
title: "Effective batch and contrastive negatives"
part: 6
tier: full
status: reviewed
tour: true
map-parent: accumulation
question: "When does a larger effective batch enlarge the CLIP similarity matrix?"
essence: "Accumulating separate contrastive losses averages more pairs per step but gives each image no more wrong captions than its microbatch holds. Gradient caching computes the joint loss over all embeddings while holding encoder activations for one microbatch at a time, at the price of a second forward pass."
graph-edges:
  needs: [accumulation, clip]
  coveredBy: [precision]
  sameIdea:
    - { to: checkpointing, why: "Both run the encoder twice so that activations need not be stored for the whole batch." }
research:
  pack: false
  sources: [gradcache, openclip, clip]
---

## Topics

- blocks: Negatives under gradient accumulation
- split: Gradient caching (main result)
- price: Computational cost
- choose: Alternatives and when to use them

## Left to other chapters

- accumulation: exact accumulation for per-example losses
- checkpointing: recomputing activations within one network
- clip: the contrastive loss
- temperature: what the temperature does to the gradient
- noise: false negatives in a larger grid
- siglip: the sigmoid loss
- affinity: matching a teacher's softmax over the batch
