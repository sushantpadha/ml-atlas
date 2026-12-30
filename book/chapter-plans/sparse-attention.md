---
title: "Sparse attention"
part: 3
tier: standard
status: reviewed
map-parent: sliding-window
question: "How can selected long-range links supplement local attention?"
essence: "A sparse pattern computes attention only for chosen query-key pairs, reducing work when the pattern stays sparse."
graph-edges:
  needs: [sliding-window, attention]
  coveredBy: [linear-attention]
research:
  pack: false
  sources: [sparse, longformer, bigbird, nsa]
---

## Topics

- relay: Local and strided masks
- two: Two-layer reach and pair count
- kinds: Global tokens and content-dependent masks

## Old plan, to trim

Compare local and strided routes. Distinguish permitted edges from FlashAttention tiling.
