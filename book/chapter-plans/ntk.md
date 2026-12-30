---
title: "Neural tangent kernels"
part: 1
tier: standard
status: done
map-parent: kernels
question: "When does training a network amount to regression with a fixed kernel?"
essence: "The gradients of a network's output define the neural tangent kernel, which governs how gradient descent changes the function the network computes. In a particular infinite-width limit with a smooth activation the kernel stays fixed over any finite training time. Training with squared error is then regression with that kernel, apart from a term set by the random initial function, and the network learns no features."
graph-edges:
  needs: [kernels, gradients]
research:
  pack: false
  sources: [ntk, lewkowycz20, chizat-lazy, arora-cntk, lee-finite, shankar-kernels, fort-kernel, ghorbani-outperform, allenzhu-li, yang-hu, bishop]
---

## Topics

- linearise: Linearising a network around its initialisation
- limit: The infinite-width limit (main result)
- solution: Training with a constant kernel
- lazy: Lazy training and the role of scale
- evidence: Comparison with trained networks
- limits: Limits and open questions

## Left to other chapters

- kernels: positive semidefinite kernels and the form of the solution
- kernel-approximation: replacing a kernel by random features
- mlp: features learned by hidden layers
