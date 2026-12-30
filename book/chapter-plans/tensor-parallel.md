---
title: "Tensor parallelism"
part: 6
tier: standard
status: reviewed
map-parent: collectives
question: "How can one layer span several GPUs?"
essence: "Split its weight operations across devices and communicate partial results where required."
graph-edges:
  needs: [collectives, matmul]
  coveredBy: [zero]
  sameIdea:
    - { to: online-softmax, why: "A loss over a split vocabulary needs a maximum, a sum and the target's score for each token." }
research:
  pack: false
  sources: [megatron, meshtf, scaling-gpus, llama3, zero-paper]
---

## Topics

- cut: Splitting a matrix
- pair: Pairing column and row splits
- reach: The communication limit on the number of GPUs
- details: Embeddings, normalisation and dropout

## Old plan, to trim

Split paired matrix products and locate reductions. Pipeline-parallel splits depth.
