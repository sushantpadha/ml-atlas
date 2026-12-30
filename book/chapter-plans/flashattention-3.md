---
title: "FlashAttention-3"
part: 6
tier: standard
status: reviewed
map-parent: flashattention-2
question: "What changed for newer GPU hardware?"
essence: "FlashAttention-3 uses the asynchronous matrix products and copy unit of NVIDIA's Hopper GPUs to overlap one tile's softmax with another's products, and loading with computing. In FP16 it gives FlashAttention-2's output up to rounding; its FP8 mode is faster but changes the numerical error."
graph-edges:
  needs: [flashattention-2]
  coveredBy: [flashattention]
  sameIdea:
    - { to: ptq, why: "As in post-training quantisation, one large entry sets the scale of a tensor and wastes levels on the rest; FP8 attention scales each tile and rotates the inputs." }
  fixes:
    - { to: flashattention-2, why: "Warp specialisation and overlapped products and softmax raise FP16 utilisation on Hopper; FP8 is a separate numerical mode.", source: flash3 }
research:
  pack: false
  sources: [flash3, h100, flash2]
---

## Topics

- idle: Synchronous kernels on Hopper
- pingpong: Ping-pong scheduling (main result)
- copy: Producer and consumer warps
- fp8: FP8 and a random rotation

## Left to other chapters

- flashattention: the tiled algorithm
- flashattention-2: the work split between blocks and warps
- tensor-cores: what a matrix unit computes
- ptq: number formats, scales and quantisation error
- flashattention-later: kernels for later chips
