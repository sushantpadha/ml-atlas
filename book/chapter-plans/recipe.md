---
title: "The model, loss and optimizer recipe"
part: 1
tier: full
status: reviewed
tour: true
map-parent: null
question: "What must a training loop specify before it can learn?"
essence: "A training loop needs a model, which fixes the possible predictions, a loss, which scores them against targets, and an optimiser, which searches for parameters with a small average loss. The loss decides which prediction is best, and a small training loss shows neither that the loss measures what we want nor that new data will be predicted well."
graph-edges:
  needs: [sgd, mle]
  coveredBy: [generalisation]
research:
  pack: false
  sources: [bishop, linreg, gpt2, karpathy-recipe, christiano17]
---

## Topics

- one: The loss determines the prediction
- three: Model, loss and optimiser (main result)
- loop: Gradient descent and the step size
- modern: The recipe across models, and two tests
- trap: The training loss as a proxy

## Left to other chapters

- mle: maximum likelihood in general
- sgd: descent on sampled batches
- generalisation: what a small training loss implies for other examples
- gpt: the softmax classifier on learned features that predicts tokens
- sft: the same model and loss on other data
- reward-models: a loss learned from comparisons of two outputs
- rlhf: a learned loss that stops matching preferences when optimised hard
