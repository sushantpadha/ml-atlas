---
title: "Kernel approximation"
part: 1
tier: standard
status: done
map-parent: kernels
question: "How can a kernel method be used when there are too many examples for a Gram matrix?"
essence: "Kernel approximation gives each input a few explicit coordinates whose dot products approximate the kernel, so the cost of fitting grows linearly in the number of examples. The Nystrom method builds them from a few training points and random Fourier features from sampled frequencies of a stationary kernel, and no m coordinates can beat the best rank-m approximation of the Gram matrix."
graph-edges:
  needs: [kernels, low-rank]
  sameIdea:
    - { to: low-rank, why: "The best rank-m approximation of the Gram matrix bounds what m features can achieve." }
research:
  pack: false
  sources: [williams-seeger, randomfeatures, sutherland15, rudi-rosasco, yang-nystrom, murphy]
---

## Topics

- problem: Low-rank approximation of the Gram matrix (main result)
- nystrom: The Nyström approximation
- fourier: Random Fourier features
- prediction: Prediction error under approximation
- variants: Variants and alternatives
- limits: Limits and open questions

## Left to other chapters

- kernels: the kernel, its feature space and the exact solution
- low-rank: the best approximation of a given rank
- monte-carlo: the error of an average over random draws
- linear-attention: the same idea applied to the softmax weights
- positions: sinusoids that encode where a token is
