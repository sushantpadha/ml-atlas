---
title: "Cross-entropy"
part: 0
tier: full
status: published
tour: true
map-parent: entropy
question: "How costly is it to predict distribution q when outcomes follow p?"
essence: "The log loss charges a forecast the negative logarithm of the probability it gave to what happened, and its average under the true law is the entropy of that law plus the KL divergence from it to the forecast. When the entropy is finite no forecast does better than the truth, and fitting by this loss picks the model closest to the truth in KL divergence, if one exists."
graph-edges:
  needs: [entropy]
research:
  pack: true
  sources: [gneiting07, dawid-local, parry12, shannon48, bishop, murphy, ssbd, stats311, deletang23, hui-belkin]
---

## Topics

- problem: Loss functions for probabilistic forecasts
- history: Entropy and scoring rules from 1948 to 2012
- proper: Proper scoring rules
- decomposition: The cross-entropy decomposition (main result)
- locality: Characterisation of the logarithmic score
- coding: Entropy and optimal code lengths
- likelihood: Maximum likelihood as KL projection
- conditional: Conditional models and misspecification
- direction: Direction and support of the divergence
- finite: Finite samples and MAP estimation
- alternatives: Alternative scoring rules
- evidence: Evidence from compression and classification
- limits: Limits and open questions

## Appendix

- proof-locality: Proof of the locality theorem
- densities: Densities and differential entropy
- axioms: Shannon's axioms
- information: Mutual information

## Left to other chapters

- entropy: the uncertainty of a single law
- kl: the properties of the divergence
- mle: consistency, spread and efficiency of the fitted parameter
- logistic: the logistic loss and the calibration of fitted models
- softmax: the loss over several classes and its gradient
- reverse-kl: fitting in the other direction of the divergence
- priors-map: priors and posterior modes in general
- ridge: the squared penalty from a Gaussian prior
