---
title: "FlashAttention-2"
part: 6
tier: standard
status: reviewed
map-parent: flashattention-backward
question: "What bottlenecks remained after avoiding the N by N tensor?"
essence: "Better work partitioning and fewer non-matmul operations improve parallelism and utilisation."
graph-edges:
  needs: [flashattention]
  sameIdea:
    - { to: tensor-cores, why: "Work outside the matrix units costs 16 times as much on an A100." }
  fixes:
    - { to: flashattention, why: "Better work partitioning and fewer non-matmul operations give about twice FlashAttention's speed on an A100.", source: flash2 }
research:
  pack: false
  sources: [flash2, ampere]
---

## Topics

- gap: Where the remaining time goes
- slow: Arithmetic outside the matrix products
- blocks: Parallelising over queries
- warps: Partitioning a tile between warps
- result: Measured speed

## Old plan, to trim

Compare warp work partition and non-matrix cost. The next version overlaps operations.
