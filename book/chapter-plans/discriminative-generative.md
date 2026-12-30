---
title: "Discriminative and generative models"
part: 1
tier: standard
status: reviewed
map-parent: recipe
question: "What does each type of classifier learn?"
essence: "A discriminative model learns the label given the input, and a generative one models inputs and labels together and obtains the label by Bayes' rule. When both can express the same conditionals, direct fitting has the lower or equal conditional log loss with unlimited data, but need not be ahead on a small sample."
graph-edges:
  needs: [recipe, random-variables]
  coveredBy: [logistic]
research:
  pack: false
  sources: [bishop, ngjordan, cs229, efron75]
---

## Topics

- fog: Two routes to one posterior
- extra: What a model of the inputs adds
- race: Sample efficiency against asymptotic error (main result)
- modern: Language models and contrastive models

## Left to other chapters

- logistic: fitting the conditional of two classes
- naive-bayes: the word-count generative classifier
- gda: the Gaussian generative classifier
- bayes: Bayes' rule
- gpt: predicting each token from the previous ones
- clip: picking which caption fits an image
