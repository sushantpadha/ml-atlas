---
title: "Double descent"
part: 1
tier: short
status: reviewed
map-parent: bias-variance-tradeoff
question: "Why can test error fall again as a model grows beyond interpolation?"
essence: "Among the fits with zero training error, the one with the smallest norm can have a test error that peaks where the model first fits every training example and then falls as features are added. The peak and the second descent are not certain, since a well-chosen ridge penalty can remove the peak and the second descent need not go below the first minimum."
graph-edges:
  needs: [bias-variance-tradeoff]
  coveredBy: [generalisation]
  sameIdea:
    - { to: ridge, why: "Smallest-norm least squares, the fit that shows the peak, is ridge regression with its penalty sent to zero. In the linear model of Hastie and colleagues, a well-chosen positive penalty does at least as well and has no peak.", source: ridgeless }
research:
  pack: false
  sources: [belkin, nakkiran, ridgeless, loog]
---

## Topics

- peak: Beyond the interpolation threshold
- why: Why the peak sits at the threshold (main result)

## Left to other chapters

- bias-variance-tradeoff: the error up to the peak
- generalisation: measuring error on held-out data
- ridge: the penalty and the noise it stops amplifying
- linear: when least squares weights are unique
- chinchilla: dividing a budget between size and data
