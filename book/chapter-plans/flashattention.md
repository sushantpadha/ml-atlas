---
title: "FlashAttention"
part: 6
tier: full
status: reviewed
map-parent: online-softmax
question: "How does exact attention avoid quadratic intermediate traffic?"
essence: "FlashAttention computes exact softmax attention tile by tile in one kernel, using online softmax, so the N by N scores and weights are never written to device memory. With head width d_h and M words of fast memory between d_h^2 and N d_h, traffic falls from order N^2 words to order N^2 d_h^2 / M, while arithmetic stays quadratic in N."
graph-edges:
  needs: [online-softmax, attention-tiling]
  sameIdea:
    - { to: gpu-tiled-matmul, why: "Load input tiles once, combine them on chip and keep a running sum." }
    - { to: online-softmax, why: "Both change the reference maximum without discarding earlier contributions." }
  makesPractical:
    - { to: attention, why: "Tiling Q, K, and V in fast SRAM avoids materialising the quadratic attention matrix in HBM so long sequences fit in memory.", source: flash }
research:
  pack: false
  sources: [flash, flash2, online, ampere, torchmha, sdpa]
---

## Topics

- assemble: One kernel for scores, softmax and values (main result)
- budget: Loading and arithmetic within one step
- measured: Traffic, time and memory
- run: Exactness, masks and limits

## Appendix

- attend: FlashAttention as a Triton tile program

## Left to other chapters

- attention-io: the traffic of separate attention kernels
- attention-tiling: block products and their traffic count
- online-softmax: the running statistics and their associativity
- flashattention-backward: the backward pass
- flashattention-2: work partitioning and arithmetic outside matrix products
- flashattention-3: overlapping work on newer GPUs
- triton: programming with tiles
