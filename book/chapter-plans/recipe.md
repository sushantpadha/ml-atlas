---
title: "The model, loss and optimizer recipe"
part: 1
tier: full
status: reviewed
tour: true
map-parent: null
question: "What must a training loop specify before it can learn?"
essence: "A model makes predictions, a loss scores them against targets, and an optimizer changes parameters using gradients."
graph-edges:
  needs: [sgd, mle]
  coveredBy: [generalisation]
research:
  pack: false
  sources: [bishop, linreg, gpt2, karpathy-recipe, christiano17]
---

## Topics

- one: The loss determines the prediction
- three: Model, loss and optimiser
- loop: Gradient descent and the step size
- modern: The recipe across models, and two tests
- trap: The training loss as a proxy

## Old plan, to trim

Connect a prediction rule to data and loss. Generalisation asks how to test it.
