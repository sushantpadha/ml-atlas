---
title: "Gaussian discriminant analysis"
part: 1
tier: short
status: published
map-parent: discriminative-generative
question: "How can Gaussian class models produce a classifier?"
essence: "Gaussian discriminant analysis fits a Gaussian density to the inputs of each class and classifies by Bayes' rule. With a shared covariance the boundary is a hyperplane and the posterior has the form of logistic regression, and with separate covariances the boundary is in general quadratic."
graph-edges:
  needs: [discriminative-generative, gaussians, bayes]
  coveredBy: [logistic]
  sameIdea:
    - { to: logistic, why: "With two classes and a shared covariance, both give a sigmoid of a linear score. This chapter gets the weights from class means and a covariance, and logistic regression by maximising the conditional likelihood.", source: cs229 }
research:
  pack: false
  sources: [bishop, cs229]
---

## Topics

- bells: Two Gaussian classes
- linear: Shared covariance gives a linear boundary (main result)
- compare: Comparison with logistic regression

## Left to other chapters

- discriminative-generative: the two routes to the posterior, compared
- logistic: fitting the boundary by conditional likelihood
- softmax: the exponential form for any number of classes
- zero-shot: class rows made from text in a learned space
- gaussians: the Gaussian density
