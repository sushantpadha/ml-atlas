---
title: "FlashAttention-2"
part: 6
tier: standard
status: reviewed
map-parent: flashattention-backward
question: "What bottlenecks remained after avoiding the N by N tensor?"
essence: "FlashAttention-2 computes the same attention output with less arithmetic outside matrix products, more independent thread blocks and less communication between warps. The first matters because float32 arithmetic outside an A100's tensor cores runs at a sixteenth of the FP16 matrix-product rate; the others keep SMs from idling and warps from waiting on one another."
graph-edges:
  needs: [flashattention]
  coveredBy: [flashattention]
  sameIdea:
    - { to: tensor-cores, why: "The 16 to 1 gap between tensor cores and ordinary cores on an A100 makes a few scalar operations cost as much time as many matrix operations." }
  fixes:
    - { to: flashattention, why: "Better work partitioning and fewer non-matmul operations give about twice FlashAttention's speed on an A100.", source: flash2 }
research:
  pack: false
  sources: [flash2, ampere]
---

## Topics

- gap: Where the remaining time goes
- slow: Arithmetic outside the matrix products (main result)
- blocks: Parallelising over queries
- warps: Partitioning a tile between warps
- result: Measured speed

## Left to other chapters

- flashattention: the tiled algorithm and its traffic
- online-softmax: the running maximum and sums
- flashattention-backward: the block gradients
- tensor-cores: the matrix units and their peak
- flashattention-3: overlapping products and softmax
