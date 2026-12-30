---
title: "Bandwidth in numbers"
part: 6
tier: full
status: reviewed
tour: true
map-parent: memory
question: "How do we judge whether a GPU can feed its arithmetic units?"
essence: "Compare bytes per second at each memory level using measured bandwidth for the actual device."
graph-edges:
  needs: [memory]
  coveredBy: [profiling]
research:
  pack: false
  sources: [ampere, t4, h100, volta-latency, cudabest, rtx4050, flash, torchcuda]
---

## Topics

- sweep: The bandwidth bound
- pins: Peak bandwidth from width and clock
- measured: Measured bandwidth
- feed: Bandwidth relative to arithmetic

## Old plan, to trim

Count reads and writes across a named boundary. Intensity adds useful work.
