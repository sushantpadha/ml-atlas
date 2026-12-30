---
title: "Train and test error"
part: 1
tier: full
status: published
tour: true
map-parent: recipe
question: "How far can a training or test score be trusted on new data, and what does reusing a test set cost?"
essence: "A predictor chosen to fit a sample usually does better on that sample than on new data from the same source. The gap can be bounded by how many predictors the choice could have produced, or by how much it depends on any one example, and neither bound covers data from a changed distribution."
graph-edges:
  needs: [recipe, sampling]
research:
  pack: true
  sources: [randomlabels, recht, d2lgeneral, ssbd, esl, blumhardt, dworkholdout]
---

## Topics

- exam: Training error and held-out error
- noise: The error of a fixed predictor
- choose: Selecting among models (main result)
- reuse: Adaptive reuse of a validation set
- classes: Infinite classes
- stability: Stability and regularisation
- same: New data from a different distribution
- decomposition: Bias and variance across training sets
- modern: Interpolation, random labels and language models
- limits: Limits and open questions

## Appendix

- appendix-mcdiarmid: McDiarmid's inequality
- appendix-sauer: the Sauer-Shelah-Perles lemma
- appendix-other: no free lunch and PAC-Bayes

## Left to other chapters

- recipe: how the loss determines the prediction
- ridge: how a penalty on the weights shrinks them
- svm: margins and the leave-one-out bound
- bias-variance-tradeoff: diagnosing bias and variance
- double-descent: test error past interpolation
- regularisation: penalties, dropout and early stopping
- contamination: test examples that leaked into training
- evaluation: measuring language models on benchmarks
