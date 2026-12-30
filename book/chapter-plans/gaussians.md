---
title: "Gaussians"
part: 0
tier: standard
status: planned
map-parent: variance
question: "Why are mean and variance enough to specify a normal distribution?"
essence: "A Gaussian with a positive definite covariance matrix has a density fixed entirely by its mean vector and that matrix. The density depends on a point only through its squared distance from the mean measured with the inverse covariance, so its level sets are ellipsoids."
graph-edges:
  needs: [matmul, variance]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: The normal law and its history
- univariate: The density in one dimension
- multivariate: The multivariate density and its covariance (main result)
- level-sets: Mahalanobis distance and ellipsoidal level sets
- limits: Data that are not Gaussian

## Left to other chapters

- random-variables: densities and change of variables
- variance: variance and covariance of any law
- mle: fitting the mean and variance, and the bias of the fitted variance
- kl: the divergence between two Gaussians
- cross-entropy: differential entropy and the entropy of a Gaussian
- gda: one Gaussian per class and the boundary between classes
