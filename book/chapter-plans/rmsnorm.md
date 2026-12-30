---
title: "RMSNorm"
part: 3
tier: short
status: published
map-parent: block
question: "How can a layer control activation scale without subtracting the mean?"
essence: "RMSNorm divides each token's features by their root mean square and applies a learned gain, without subtracting the mean. Ignoring the small stabilising constant, its output does not change when a row is rescaled by a positive number, but unlike layer norm it changes when a constant is added to every feature."
graph-edges:
  needs: [layernorm, variance]
  coveredBy: [block]
  sameIdea:
    - { to: dot, why: "Before the gain, RMSNorm only rescales a nonzero row, so its direction, which cosine similarity compares, is unchanged." }
  tradesOff:
    - { to: layernorm, why: "RMSNorm drops the mean subtraction of layer norm. Its paper saved 7 to 64 percent of running time at comparable quality, and the output now changes when a constant is added to all features.", source: rmsnorm }
research:
  pack: false
  sources: [rmsnorm, llama]
---

## Topics

- half: Root mean square normalisation (main result)
- why: Invariance and computational cost

## Left to other chapters

- layernorm: layer norm, its gradient and its invariances
- block: where the norm sits, and the translation experiment comparing the two
- initialisation: signal scale in deep stacks
