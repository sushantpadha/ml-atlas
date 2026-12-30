---
title: "Maximum likelihood"
part: 0
tier: full
status: published
tour: true
map-parent: cross-entropy
question: "How close to the truth does the parameter that best fits the data come, and can another method come closer?"
essence: "Maximum likelihood takes the parameter under which the observed data have the largest probability or density. In a regular model with independent draws it approaches the member of the family closest to the data in KL divergence with errors like those of a sample mean, and when the model is correct no regular estimator has a smaller large-sample variance."
graph-edges:
  needs: [cross-entropy, sampling, variance]
research:
  pack: true
  sources: [fisher-mle, stigler-mle, bishop, freedman-mle-sandwich, kunstner-fisher]
---

## Topics

- introduction: Introduction and history
- likelihood: The likelihood function and the estimator
- consistency: Consistency of the estimator
- score: The score and the Fisher information
- asymptotics: Asymptotic distribution of the estimator (main result)
- misspecification: Estimation under a misspecified model
- bounds: Information bounds and efficiency
- intervals: Standard errors and confidence intervals
- failures: Failures of the regularity conditions
- evidence: Coverage and standard errors in practice
- limits: Limits and open questions

## Appendix

- metric: Fisher information as a metric
- convex: Consistency for convex losses
- matrix: The matrix information bound
- quadratic: Quadratic log likelihoods

## Left to other chapters

- cross-entropy: likelihood as KL projection and the penalised objective
- priors-map: probability statements about parameters
- logistic: separation and the existence of the fitted weights
- discriminative-generative: the comparison of logistic regression with a generative fit
- policy-gradients: baselines that rely on the mean of the score being zero
- gradients: steepest descent under a chosen norm
- em: likelihoods with hidden variables and their unbounded mixtures
