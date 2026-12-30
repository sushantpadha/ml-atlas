---
title: "Curvature and conditioning"
part: 0
tier: standard
status: planned
map-parent: chain
question: "Why can one learning rate work in one direction but fail in another?"
essence: "The eigenvalues of the Hessian are the curvatures of a loss along its eigenvectors. On a quadratic with a positive definite Hessian, gradient descent converges only for steps below two divided by the largest eigenvalue, so progress is slow along a direction with a much smaller one."
graph-edges:
  needs: [gradients, chain, eigenvectors]
  coveredBy: [gradients, sgd]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: One step size for directions of unequal curvature
- hessian: The Hessian and the quadratic model of a loss
- stability: Step size limits along each eigenvector (main result)
- conditioning: The condition number
- newton: Newton's method and the cost of the Hessian
- limits: Losses that are not quadratic

## Left to other chapters

- eigenvectors: eigenvalues and eigenvectors of symmetric matrices
- gradients: the descent lemma and steepest descent in a chosen norm
- sgd: convergence with sampled gradients
- momentum: reducing the zigzag with past gradients
- adam: one step size for each coordinate
- backprop: Hessian-vector products without forming the matrix
- structured: pruning with a diagonal approximation of the Hessian
