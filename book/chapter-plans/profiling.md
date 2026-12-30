---
title: "Profiling GPU work"
part: 6
tier: standard
status: published
map-parent: roofline
question: "How do we tell what actually limits a kernel?"
essence: "To find what limits a GPU program, first find where the GPU waits for work, then rank the kernels by total time, then compare the largest with its roofline bound. Each answer decides whether the next question matters."
graph-edges:
  needs: [roofline, cuda-kernel]
  sameIdea:
    - { to: cpu-gpu, why: "Amdahl's law bounds both: the serial part limits what a GPU can gain, and the untouched part of a step limits what a faster kernel can gain." }
research:
  pack: false
  sources: [brrr, nsight, roofline-paper, nvidia-smi, torch-tuning]
---

## Topics

- guess: The order of measurement (main result)
- busy: Is the GPU busy?
- list: Which kernels take the time?
- limit: What limits the largest one?

## Left to other chapters

- roofline: the bound and its ridge point
- bandwidth: synchronised timing and measured rates
- occupancy: what limits resident warps
- coalescing: repairing an index pattern
- synchronisation: barriers inside one kernel
- torch-compile: fusing operations to cut launches
