---
title: "Lasso regression"
part: 1
tier: standard
status: published
map-parent: linear
question: "How can a linear model set some coefficients exactly to zero?"
essence: "The lasso adds the sum of the absolute weights, times a penalty strength, to half the squared error. A feature has weight zero whenever its inner product with the residual is smaller in size than that strength, so a large enough strength gives exact zeros. The selected features need not be the ones that generated the target, and the penalty biases the weights that remain towards zero."
graph-edges:
  needs: [linear]
  tradesOff:
    - { to: ridge, why: "The lasso sets some weights exactly to zero, which ridge does not. In Tibshirani's simulations it predicted better than ridge with a few large or moderate true weights, and worse with many small ones.", source: lasso }
research:
  pack: false
  sources: [lasso, esl, bishop, zouhastie, zhaoyu, beckteboulle, monosemantic, gaosae]
---

## Topics

- useless: Why ridge keeps every feature
- corner: Soft thresholding
- optimality: Optimality conditions (main result)
- compute: Computing the solution
- read: Reading the selected features
- evidence: Prediction error against ridge and subset selection
- sparse: Sparse codes and sparse weights
- limits: Limits and questions

## Left to other chapters

- linear: least squares and its normal equations
- ridge: the squared penalty and its shrinkage
- logistic: the log loss, another loss that can take the penalty
- interpretability: sparse autoencoders on a language model's activations
- structured: zero patterns that a dense kernel can use
- magnitude: removing the small weights of a trained network
