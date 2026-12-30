---
title: "Gradient descent and SGD"
part: 0
tier: full
status: published
tour: true
map-parent: null
question: "How can a model improve without evaluating the entire dataset each step?"
essence: "Stochastic gradient descent steps against a gradient averaged over a sampled batch, which is right on average and whose cost does not grow with the dataset. For a smooth, strongly convex loss, gradient noise of bounded variance and a small constant step, the expected error is bounded by a geometrically decaying term plus a floor proportional to the step size divided by the batch size."
graph-edges:
  needs: [gradients, sampling, variance]
research:
  pack: true
  sources: [bcn18, goyal17, shallue19, mccandlish18, sutskever13, lessard16, kidambi18, sgdr, smith18, keskar17, dinh17, zhang-heavytail, rr20, bottou-bousquet, robbins-monro, murphy, ssbd]
---

## Topics

- introduction: Finite-sum minimisation and stochastic approximation
- sampling: Unbiased gradient estimates
- one-step: Expected descent in one stochastic step
- convergence: Strong convexity and constant-step convergence (main result)
- decay: Learning rate decay
- batch-size: Batch size and linear learning rate scaling
- cost: Component-gradient cost at a target accuracy
- momentum: Momentum and quadratic conditioning
- evidence: Empirical comparisons of update rules and batch sizes
- variants: Optimisation regimes and method selection
- limits: Limits of the stochastic gradient model

## Appendix

- sampling-order: Sampling without replacement and reshuffling
- iterate-noise: Gradient noise that depends on the iterate
- diminishing: Convergence with diminishing steps
- inverse-time: The inverse-time convergence bound
- noise-scale: A local gradient noise scale
- averaging: Iterate averaging
- spectral: Heavy-ball roots and stationary covariance
- nonconvex: Expected gradient norms for nonconvex objectives
- generalisation-budgets: Generalisation at different budgets
- variance-reduction: Variance reduction for finite sums

## Left to other chapters

- gradients: the descent lemma and steepest descent under a norm
- variance: the variance of a sample mean
- momentum: the momentum buffer on a quadratic and its conventions in code
- decay: the choice of schedule once the step must fall
- adam: one step size for each coordinate
- warmup: the ramp at the start of a large batch run
- curvature: the condition number
- accumulation: splitting a batch that does not fit in memory
