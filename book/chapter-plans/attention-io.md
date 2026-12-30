---
title: "Attention reads and writes"
part: 6
tier: standard
status: published
map-parent: null
question: "What data movement does ordinary attention perform?"
essence: "If dense self-attention runs as separate kernels that pass scores and weights through device memory, each head writes and rereads two N by N matrices. For float16 data the matrix products then do at most about d_h/2 operations per byte moved, where d_h is the head width, however long the sequence."
graph-edges:
  needs: [attention, memory, roofline]
  sameIdea:
    - { to: arithmetic-intensity, why: "Arithmetic intensity applied to attention: the score and weight matrices crossing device memory pin operations per byte near half the head width." }
research:
  pack: false
  sources: [flash, roofline-paper, ampere]
---

## Topics

- ledger: Memory traffic for one attention head
- limit: Operational intensity and the Roofline bound (main result)
- flops: Measured traffic and runtime

## Left to other chapters

- attention-matrix: whether the score matrix fits on chip
- attention-tiling: computing the products block by block
- flashattention: the exact algorithm that avoids this traffic
- arithmetic-intensity: operations per byte
- roofline: the bound that intensity gives
- gpu-tiled-matmul: what a matrix kernel loads and what caches serve
