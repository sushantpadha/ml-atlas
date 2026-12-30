---
title: "Bandwidth in numbers"
part: 6
tier: full
status: reviewed
tour: true
map-parent: memory
question: "How do we judge whether a GPU can feed its arithmetic units?"
essence: "A kernel that moves W bytes across a link that carries at most B bytes per second runs for at least W/B seconds, however fast its arithmetic. The peak B of a memory interface follows from its width and the rate of each wire, and measured rates fall below it."
graph-edges:
  needs: [memory]
  coveredBy: [profiling]
research:
  pack: false
  sources: [ampere, t4, h100, volta-latency, cudabest, rtx4050, flash, torchcuda]
---

## Topics

- sweep: The bandwidth bound (main result)
- pins: Peak bandwidth from width and clock
- measured: Measured bandwidth
- feed: Bandwidth relative to arithmetic

## Left to other chapters

- memory: the capacity and latency of each level
- coalescing: bytes a warp requests and does not use
- arithmetic-intensity: operations per byte
- roofline: the joint bound from arithmetic and bytes
- interconnects: the links between GPUs
