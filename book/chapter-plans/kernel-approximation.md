---
title: "Kernel approximation"
part: 1
tier: standard
status: done
map-parent: kernels
question: "How can a kernel method be used when there are too many examples for a Gram matrix?"
essence: "Replace the implicit feature map by an explicit one with few coordinates whose dot products approximate the kernel."
graph-edges:
  needs: [kernels]
  sameIdea:
    - { to: low-rank, why: "The best rank-m approximation of the Gram matrix bounds what m features can achieve." }
research:
  pack: false
  sources: [williams-seeger, randomfeatures, sutherland15, rudi-rosasco, yang-nystrom, murphy]
---

## Topics

- problem: Low-rank approximation of the Gram matrix
- nystrom: The Nyström approximation
- fourier: Random Fourier features
- prediction: Prediction error under approximation
- variants: Variants and alternatives
- limits: Limits and open questions
