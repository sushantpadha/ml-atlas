---
title: "Bias-variance tradeoff"
part: 1
tier: standard
status: reviewed
map-parent: generalisation
question: "Why can a more flexible model have lower training error yet worse test error?"
essence: "Greater flexibility can reduce systematic error while increasing sensitivity to the sampled training set."
graph-edges:
  needs: [generalisation, statistical-bias-variance]
  coveredBy: [generalisation]
research:
  pack: false
  sources: [bishop, d2lgeneral, esl]
---

## Topics

- crews: Variation across training sets
- split: The decomposition of squared error
- which: Diagnosing bias and variance
- modern: The decomposition beyond polynomials

## Old plan, to trim

Explain test error across repeated training sets. Double-descent tests the usual curve.
