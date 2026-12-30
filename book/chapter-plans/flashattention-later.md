---
title: "After FlashAttention-3"
part: 6
tier: short
status: reviewed
map-parent: flashattention-3
question: "How should later attention kernels be compared?"
essence: "A newer chip can move a kernel's limit to another unit: the B200 doubles the H100's tensor-core rate but not its exponential rate, so at head width 128 exponentials take as long as matrix products. Kernels should be compared by exactness, supported shapes, chip, limiting unit and measured workload."
graph-edges:
  needs: [flashattention-3]
  coveredBy: [flashattention]
research:
  pack: false
  sources: [flash4, flash3, gpu]
---

## Topics

- tilt: Which unit limits a tile (main result)
- compare: Comparing attention kernels

## Left to other chapters

- flashattention-3: overlapping softmax with matrix products
- flashattention-2: how work is split between warps
- flashattention: the tiled algorithm
- triton: what a tile program can express
- roofline: bounds from peak rates
