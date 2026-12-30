---
title: "Adam"
part: 0
tier: full
status: published
tour: true
map-parent: momentum
question: "How can one learning rate serve weights whose gradients differ in size by orders of magnitude, and what is lost in doing so?"
essence: "Adam divides an average of recent gradients by their recent root mean square, coordinate by coordinate, after correcting both for their start at zero. Without the small constant in the denominator, rescaling a coordinate's gradients leaves its updates unchanged, but for any averaging rates with the first below the square root of the second, there are convex problems on which Adam does not converge."
graph-edges:
  needs: [momentum, variance]
research:
  pack: true
  sources: [adam, amsgrad, adam-converge, adamw, adagrad, rmsprop, radam, prenorm, mayarats19, kosson24, kunstner24, wilson17, choi19, murphy]
---

## Topics

- introduction: One step size for unequal coordinates
- preconditioning: Diagonal preconditioning and AdaGrad
- moments: Moment estimates and bias correction
- step-size: Scale invariance and the step bound (main result)
- signal-noise: Signal, noise and curvature
- convergence: Failure of convergence and its repairs
- decoupled-decay: Decoupled weight decay
- warmup: Learning rate warmup
- evidence: Evidence on language tasks and generalisation
- variants: Variants and their memory costs
- limits: Limits and open questions

## Appendix

- counterexample: A periodic problem on which Adam fails
- amsgrad-bound: The AMSGrad regret bound without momentum
- radam: The RAdam variance correction

## Left to other chapters

- momentum: the average of past gradients
- gradients: steepest descent under a norm
- mle: the Fisher information
- curvature: the Hessian and Newton's method
- adamw: weight decay outside the adaptive step
- warmup: the ramp at the start of training
- batchnorm: weight decay on scale-invariant weights
- sgd: convergence of sampled gradient steps and batch size
