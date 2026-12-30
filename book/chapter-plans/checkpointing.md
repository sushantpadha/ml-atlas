---
title: "Activation checkpointing"
part: 6
tier: full
status: published
tour: true
map-parent: memory
question: "How can training retain fewer intermediate activations?"
essence: "Activation checkpointing saves the inputs of selected groups of layers and recomputes the rest in the backward pass, with unchanged gradients if the replay repeats the first run. For n equal layers, about sqrt(n) groups cut the stored layer inputs from n to about 2 sqrt(n) for at most one more forward pass."
graph-edges:
  needs: [backprop]
  coveredBy: [backprop]
research:
  pack: false
  sources: [sublinear, scaling-transformer, torchcheckpoint, gruslys-bptt]
---

## Topics

- kept: Why training keeps activations
- segments: Groups of layers (main result)
- blocks: Where to cut a transformer
- limits: Conditions and limits

## Left to other chapters

- backprop: why the backward pass needs saved inputs, and the proof of the segment count
- flashattention-backward: recomputing attention scores inside one operation
- effective-batch: gradient caching for a contrastive loss
- accumulation: splitting a batch into microbatches
- precision: storing activations in 16 bits
- zero: sharding the weights and optimiser state
