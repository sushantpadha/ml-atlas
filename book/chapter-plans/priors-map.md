---
title: "Priors and MAP"
part: 0
tier: standard
status: planned
map-parent: bayes
question: "How does a prior affect a fitted parameter?"
essence: "A prior is a probability law for a parameter, and Bayes' rule turns it and the likelihood into a posterior law. The mode of the posterior minimises the negative log likelihood plus the negative log prior density, and it is one point that does not show how widely the posterior spreads."
graph-edges:
  needs: [bayes, mle]
  coveredBy: [cross-entropy]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Probability statements about a parameter
- posterior: The posterior law of a parameter
- conjugate: Beta priors and the posterior mean of a Bernoulli parameter
- map: The posterior mode as a penalised loss (main result)
- parameterisation: Dependence of the mode on the parameterisation
- limits: What a point estimate discards

## Left to other chapters

- bayes: the rule itself
- mle: estimation without a prior
- cross-entropy: the penalised log loss and add-one smoothing
- ridge: a Gaussian prior on regression weights
- naive-bayes: smoothing word counts in a classifier
