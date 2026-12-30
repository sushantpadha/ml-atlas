---
title: "Learning rate decay"
part: 0
tier: full
status: reviewed
tour: true
map-parent: warmup
question: "Why lower the learning rate later in training?"
essence: "Stochastic gradient descent with a constant step on a smooth, strongly convex loss with bounded noise is held at a floor proportional to the step size, so large steps early and small steps later keep the fast progress and lower the floor. For a one-dimensional noisy quadratic, the best sequence of steps fixed in advance decays as one over the step number."
graph-edges:
  needs: [sgd, warmup]
  coveredBy: [sgd]
research:
  pack: false
  sources: [mml]
---

## Topics

- floor: The floor left by a constant step
- too-fast: Why the steps must not fall too fast
- best-schedule: The best schedule for a noisy quadratic (main result)
- schedules: Schedules for a fixed horizon
- practice: Scope and interactions

## Left to other chapters

- sgd: the bound for a constant step and the conditions for convergence
- warmup: the ramp before the decay
- momentum: the buffer of past steps
- adamw: weight decay, which shrinks the parameters
- ridge: the squared penalty on weights
