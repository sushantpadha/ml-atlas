---
title: "GPU interconnects"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "What limits communication between GPUs?"
essence: "Moving V bytes between GPUs takes about L + V/W seconds, for a start-up time L and a link bandwidth W, so a message much shorter than LW bytes gets little of that bandwidth. Links between GPUs are far slower than device memory, and measured rates can be less than half of the listed peaks."
graph-edges:
  needs: []
  coveredBy: [zero]
  sameIdea:
    - { to: roofline, why: "A link has a ridge point as device memory does: if transfer and arithmetic fully overlap, the link limits a run that does fewer than C/W operations per byte sent." }
    - { to: bandwidth, why: "As for a memory interface, bytes over bandwidth bound a transfer between GPUs from below; a link adds a start-up time that decides short messages." }
    - { to: occupancy, why: "Both apply Little's law: latency times bandwidth is the number of bytes that must be in flight, from warps to memory there and along a link here." }
research:
  pack: false
  sources: [scaling-gpus, h100, cudabest, t4, zero-paper]
---

## Topics

- wall: The links and their rates
- message: The cost of one message (main result)
- shape: Inside a server and between servers

## Left to other chapters

- bandwidth: the bandwidth of a memory interface
- roofline: the ridge point
- throughput: Little's law
- collectives: moving and adding tensors across a group
- data-parallel: the gradient traffic of training
- zero: moving training state to its owners
- tensor-parallel: traffic from splitting matrix products
- pipeline-parallel: traffic between groups of layers
