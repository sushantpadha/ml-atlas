---
title: "Gradients"
part: 0
tier: full
status: reviewed
tour: true
map-parent: null
question: "Which change to a parameter lowers a scalar loss fastest locally?"
essence: "The negative gradient is the direction of steepest local decrease under Euclidean distance."
graph-edges:
  needs: [shapes, dot, matmul]
research:
  pack: true
  sources: [direction, calculus]
---

## Topics

- hill: Choosing a change of many parameters
- map: The gradient of a quadratic loss
- bill: First-order change and the Euclidean theorem
- norms: Steepest descent for a general norm
- step: Length of the step
- probe: Estimating slopes from loss values
- kinks: Points without a derivative
- limits: Limits of the gradient

## Old plan, to trim

- **Essence.** The gradient lists what a small move of each parameter costs, and it becomes a direction only after a norm fixes which moves have the same size. Reverse-mode differentiation returns all n slopes for a small constant times the cost of one evaluation, whatever n is.
- **Question.** To lower one number that depends on a million others, which way should they all move, and what does it cost to find out?
- **Main result.** Steepest descent for a chosen norm: the best first-order decrease over the unit ball is minus the dual norm of the gradient. The proof is the differentiability remainder, uniform over the ball. The second result is the cheap gradient principle, proved in full for a chain of layers.
- **Sections.**
  1. Introduction and history: Cauchy solving equations in 1847, and the many discoverers of reverse mode.
  2. The gradient as a local linear model: n slopes predict every small move.
  3. Steepest descent under a norm: the main result, with the Euclidean, diagonal and max-norm cases.
  4. Step size and the descent lemma: how far the local model can be trusted.
  5. Finite differences and random directions: what estimating the slopes by probing costs.
  6. Reverse mode and the cheap gradient principle.
  7. Memory cost of the backward pass.
  8. Non-differentiable points and what the frameworks return.
  9. Vanishing and exploding gradients: exact slopes that are of no use.
  10. Limits and open questions.
- **Appendix.** The random-direction variance calculation, conservative fields, and the operation counts behind the different constants.
- **Neighbours.** `curvature` owns the Hessian and zigzag, `backprop` the algorithm on a general graph, and `sgd` sampled gradients.
