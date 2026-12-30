---
title: "Boosting"
part: 1
tier: standard
status: reviewed
map-parent: trees
question: "How can many small trees correct one another's errors?"
essence: "Fit each new tree to the current loss gradient and add it to the ensemble."
graph-edges:
  needs: [trees, gradients]
  sameIdea:
    - { to: sgd, why: "Boosting is descent on the predictions, with a tree that carries each step to new inputs." }
research:
  pack: false
  sources: [friedman, xgboost, esl, bishop]
---

## Topics

- second: Fitting the residuals
- slope: Gradient descent on predictions
- patience: Learning rate, tree size and stopping
- stack: Additive corrections and neural networks

## Old plan, to trim

Fit residual corrections. Connect squared loss to gradients beyond regression.
