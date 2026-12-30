---
title: "Where the parameters go"
part: 5
tier: full
status: published
tour: true
map-parent: null
question: "Where in a transformer block are the weights, and where are the multiplications?"
essence: "Weights and arithmetic have to be counted separately in a transformer block. When the MLP is four times as wide as the model, it holds two thirds of the matrix weights at any sequence length, while attention does more multiply-accumulates than the MLP once there are more than twice as many tokens as the model width."
graph-edges:
  needs: [block]
  coveredBy: [structured]
research:
  pack: false
  sources: [transformer, tiny, repo]
---

## Topics

- two: Weights and multiplications
- ledger: Counting one block (main result)
- cross: Sequence length and the dominant cost
- towers: Checking the count on OpenCLIP ViT-B/32
- decisions: What each compression method changes

## Left to other chapters

- heads: how multi-head attention is computed
- structured: what removing whole heads and channels saves
- factorisation: when two thinner maps cost less than one dense map
- roofline: what limits speed besides the operation count
- families: what a fixed smaller model should match
- ptq: storing weights and activations at lower precision
- lora: training fewer parameters while the base stays fixed
