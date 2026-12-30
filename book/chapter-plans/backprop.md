---
title: "Backprop and autodiff"
part: 2
tier: full
status: published
tour: true
map-parent: mlp
question: "How do we find every weight gradient without repeating the whole calculation?"
essence: "Reverse-mode differentiation gets the derivative of one scalar output with respect to every value in a program from one evaluation and one sweep back through it, adding the contributions of all the uses of a value. If the backward rule of every operation costs at most a constant multiple of the operation, the whole gradient costs a constant multiple of the output, but the sweep must store or recompute the forward values."
graph-edges:
  needs: [gradients, chain, mlp]
  specialCaseOf:
    - { to: chain, why: "Backpropagation is one order of applying the chain rule, from a scalar loss back to every weight, that computes the derivative at each intermediate value only once." }
research:
  pack: true
  sources: [baydin-ad, linnainmaa-ad, pytorch-autograd-docs, sublinear]
---

## Topics

- problem: Gradients of programs with many inputs
- history: Reverse accumulation from 1960 to 1986
- graphs: Programs as computational graphs
- modes: Forward and reverse accumulation
- recursion: The adjoint recursion (main result)
- network: Backpropagation in a multilayer network
- cost: Operation count of the backward sweep
- memory: Memory and checkpointing
- systems: Automatic differentiation systems
- evidence: Measured cost and gradient checks
- limits: Limits of backpropagation

## Appendix

- appendix-convolution: the backward rule of a convolution
- appendix-recursive: recursive checkpointing
- appendix-order: orders between forward and reverse
- appendix-implicit: implicit differentiation

## Left to other chapters

- chain: the chain rule theorem and Jacobian-vector products
- gradients: estimating slopes by differences, and points without a derivative
- initialisation: how the size of the gradient changes with depth
- residual: the identity path that the gradient takes through a deep stack
- layernorm: the backward pass through a normalisation
- checkpointing: where to cut a transformer to recompute activations
- curvature: what the Hessian says about step sizes
