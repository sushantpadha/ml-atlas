---
title: "Occupancy"
part: 6
tier: standard
status: reviewed
map-parent: cuda-blocks
question: "Why can a kernel with few active warps stall?"
essence: "Registers and shared memory limit how many warps an SM can keep resident. In a model with fixed latency L, sustaining bandwidth B takes B times L bytes in flight, so a kernel cannot reach B if its resident warps together request fewer at a time."
graph-edges:
  needs: [cuda-blocks, warps]
  coveredBy: [gpu-tiled-matmul]
  sameIdea:
    - { to: throughput, why: "Little's law fixes the bytes that must be in flight to sustain a memory bandwidth; occupancy asks whether the resident warps can hold them." }
    - { to: roofline, why: "Too few resident warps put a lower ceiling under the memory roof, since they cannot keep enough bytes in flight to reach peak bandwidth." }
    - { to: profiling, why: "Both use resident warps to explain a slow kernel: registers and shared memory set the number, and a profiler reads it from counters." }
research:
  pack: false
  sources: [cudabest, volta-latency, gpu]
---

## Topics

- flight: Memory latency and bytes in flight
- room: Register and shared memory limits (main result)
- fix: Independent work within a warp

## Left to other chapters

- warps: the number of warps one scheduler needs to stay busy
- throughput: Little's law
- cuda-blocks: block size limits
- shared-memory: shared-memory capacity
- profiling: reading occupancy and stall reasons
- memory: the latency of each level
