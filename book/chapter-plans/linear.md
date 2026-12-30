---
title: "Linear regression"
part: 1
tier: full
status: published
tour: true
map-parent: recipe
question: "When no weighted sum of the features matches every target, which weights should we choose, and what does each one mean?"
essence: "Linear regression predicts with a weighted sum of features, and least squares chooses the weights whose predictions are the orthogonal projection of the targets onto the span of the features. The fitted values are always unique, and the weights are unique exactly when the features are linearly independent."
graph-edges:
  needs: [recipe, matmul, variance]
  sameIdea:
    - { to: least-squares, why: "Both take the predictions closest to the targets, their projection onto the span of the columns. In regression the columns are features, and each weight is read as a statement about the data." }
research:
  pack: true
  sources: [bishop, cs229, linreg, legendre05, gauss09, stigler81, convexbook, ridgeless]
---

## Topics

- line: Fitting a line to three observations
- right-angle: The normal equations (main result)
- meaning: Interpreting a weight
- two-ways: Direct and iterative solution
- everywhere: Uses inside networks, and limits

## Left to other chapters

- recipe: squared error as Gaussian maximum likelihood
- ridge: the squared penalty, and nearly collinear features
- lasso: the absolute penalty and exact zeros
- bias-variance-tradeoff: the decomposition of test error
- double-descent: test error with at least as many weights as examples
- logistic: binary targets
- pca: distances measured at a right angle to the line
- interpretability: what a linear probe shows about a network
