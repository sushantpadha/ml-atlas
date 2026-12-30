---
title: "Arithmetic intensity"
part: 6
tier: full
status: reviewed
tour: true
map-parent: bandwidth
question: "Which ratio connects a kernel's work to data movement?"
essence: "Arithmetic intensity is a kernel's floating-point operations divided by the bytes it moves across a chosen link; below the machine's ratio of peak operations to peak bytes, that link keeps it from the arithmetic peak. For a matrix product in b by b float32 tiles it is about b/4 when the matrices are much larger than a tile."
graph-edges:
  needs: [bandwidth]
  coveredBy: [profiling]
research:
  pack: false
  sources: [roofline-paper, scaling-roofline, ampere, h100]
---

## Topics

- ratio: Operations per byte
- traffic: Traffic of a tiled matrix product (main result)
- balance: The balance point of the machine

## Left to other chapters

- bandwidth: peak and measured byte rates
- memory: why reuse cuts traffic
- roofline: the bound on speed drawn from intensity and balance point
- gpu-tiled-matmul: the tiled matrix kernel
- torch-compile: fusing kernels
