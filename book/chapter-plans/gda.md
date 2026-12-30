---
title: "Gaussian discriminant analysis"
part: 1
tier: short
status: reviewed
map-parent: discriminative-generative
question: "How can Gaussian class models produce a classifier?"
essence: "Fit a Gaussian density for each class and compare prior-weighted class likelihoods."
graph-edges:
  needs: [discriminative-generative, gaussians, bayes]
  coveredBy: [logistic]
  sameIdea:
    - { to: logistic, why: "The same sigmoid of a linear score, with weights from averages instead of descent." }
research:
  pack: false
  sources: [bishop, cs229]
---

## Topics

- bells: Two Gaussian classes
- linear: Shared covariance gives a linear boundary
- compare: Comparison with logistic regression

## Old plan, to trim

Derive class boundaries from Gaussian densities. Contrast shared and separate covariance assumptions.
