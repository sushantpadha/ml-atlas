---
title: "Bias-variance tradeoff"
part: 1
tier: standard
status: reviewed
map-parent: generalisation
question: "Why can a more flexible model have lower training error yet worse test error?"
essence: "For squared loss, the expected error at a point, averaged over training sets, is the noise plus the squared bias of the average prediction plus the variance of the prediction around that average. The identity holds for every method but does not say how either term moves as a model grows."
graph-edges:
  needs: [generalisation, statistical-bias-variance]
  coveredBy: [generalisation]
research:
  pack: false
  sources: [bishop, d2lgeneral, esl]
---

## Topics

- crews: Variation across training sets
- split: The decomposition of squared error (main result)
- which: Diagnosing bias and variance
- modern: The decomposition beyond polynomials

## Left to other chapters

- statistical-bias-variance: bias and variance of an estimator
- generalisation: bounds for the one sample you have
- double-descent: test error past interpolation
- ridge: the shrinkage that a penalty causes
- nearest-neighbours: the number of neighbours
- kernel-regression: the bandwidth
- policy-gradients: the variance of a gradient estimate
- self-consistency: a majority vote over many answers
