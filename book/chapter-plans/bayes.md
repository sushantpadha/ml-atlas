---
title: "Bayes' rule"
part: 0
tier: standard
status: planned
map-parent: random-variables
question: "How do new observations change a prior probability?"
essence: "Bayes' rule gives the probability of a hypothesis after an observation of positive probability: its prior probability times the probability of the observation under it, divided by the total probability of the observation. When the hypothesis is rare, even accurate evidence can leave it improbable."
graph-edges:
  needs: [random-variables]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Inverting a conditional probability
- rule: Conditional probability and Bayes' rule (main result)
- base-rates: Rare hypotheses and the effect of the prior
- densities: Bayes' rule for densities
- limits: What the rule does not supply

## Left to other chapters

- random-variables: joint laws and independence
- priors-map: priors over parameters and posterior modes
- naive-bayes: factoring the likelihood over features
- discriminative-generative: Bayes' rule as a way to classify
- gda: Gaussian likelihoods for each class
