---
title: "Boosting"
part: 1
tier: standard
status: reviewed
map-parent: trees
question: "How can many small trees correct one another's errors?"
essence: "Gradient boosting builds a predictor as a sum of small regression trees, each fitted to the negative gradient of the loss at the current predictions and added with a small weight. It handles any differentiable loss, but no earlier tree is refitted, so the number of rounds must be chosen on data held out from fitting."
graph-edges:
  needs: [trees, gradients]
  sameIdea:
    - { to: sgd, why: "SGD steps the parameters against a gradient. Boosting steps the predictions against theirs, with a tree that carries each step to new inputs." }
research:
  pack: false
  sources: [friedman, xgboost, esl, bishop]
---

## Topics

- second: Fitting the residuals
- slope: Gradient descent on predictions (main result)
- patience: Learning rate, tree size and stopping
- stack: Additive corrections and neural networks

## Left to other chapters

- trees: growing one tree
- gradients: the step against the gradient
- block: a network that adds corrections in its residual stream
