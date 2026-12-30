---
title: "Neural tangent kernels"
part: 1
tier: standard
status: done
map-parent: kernels
question: "When does training a network amount to regression with a fixed kernel?"
essence: "The gradients of the output define a kernel that governs training. In a certain infinite-width limit it stops changing."
graph-edges:
  needs: [kernels, gradients]
research:
  pack: false
  sources: [ntk, lewkowycz20, chizat-lazy, arora-cntk, lee-finite, shankar-kernels, fort-kernel, ghorbani-outperform, allenzhu-li, yang-hu, bishop]
---

## Topics

- linearise: Linearising a network around its initialisation
- limit: The infinite-width limit
- solution: Training with a constant kernel
- lazy: Lazy training and the role of scale
- evidence: Comparison with trained networks
- limits: Limits and open questions
