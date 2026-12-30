---
title: "FlashAttention-3"
part: 6
tier: standard
status: reviewed
map-parent: flashattention-2
question: "What changed for newer GPU hardware?"
essence: "It overlaps data movement with computation and uses hardware support for asynchronous operations and low-precision matrix arithmetic."
graph-edges:
  needs: [flashattention-2]
  sameIdea:
    - { to: ptq, why: "A single large entry sets the scale and wastes the levels of all others." }
  fixes:
    - { to: flashattention-2, why: "Warp specialisation and overlapped products and softmax raise FP16 utilisation on Hopper; FP8 is a separate numerical mode.", source: flash3 }
research:
  pack: false
  sources: [flash3, h100, flash2]
---

## Topics

- idle: Synchronous kernels on Hopper
- pingpong: Ping-pong scheduling
- copy: Producer and consumer warps
- fp8: FP8 and a random rotation

## Old plan, to trim

Schedule overlapping products and softmax. Separate hardware capabilities from the algorithm.
