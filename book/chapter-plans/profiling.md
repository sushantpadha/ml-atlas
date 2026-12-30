---
title: "Profiling GPU work"
part: 6
tier: standard
status: reviewed
map-parent: roofline
question: "How do we tell what actually limits a kernel?"
essence: "Measure time, memory traffic, occupancy and kernel launches before matching them to a performance model."
graph-edges:
  needs: [roofline, cuda-kernel]
research:
  pack: false
  sources: [brrr, nsight, roofline-paper, nvidia-smi, torch-tuning]
---

## Topics

- guess: The order of measurement
- busy: Is the GPU busy?
- list: Which kernels take the time?
- limit: What limits the largest one?

## Old plan, to trim

Move from timeline to kernel counters. Compare a measured limit with roofline.
