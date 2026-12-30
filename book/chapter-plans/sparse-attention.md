---
title: "Sparse attention"
part: 3
tier: standard
status: reviewed
map-parent: sliding-window
question: "How can selected long-range links supplement local attention?"
essence: "A sparse pattern scores only chosen query-key pairs. A local-window layer followed by one that reads at intervals of about the square root of the length gives every earlier position a path to each later one with far fewer pairs, though a path does not mean a trained model uses it."
graph-edges:
  needs: [sliding-window, attention]
  coveredBy: [linear-attention]
research:
  pack: false
  sources: [sparse, longformer, bigbird, nsa]
---

## Topics

- relay: Local and strided masks
- two: Two-layer reach and pair count (main result)
- kinds: Global tokens and content-dependent masks

## Left to other chapters

- sliding-window: the local window and its cache
- masks: how excluded pairs are removed from the softmax
- linear-attention: cutting the cost by factorising the similarity
- flashattention: computing exact attention without storing the score matrix
