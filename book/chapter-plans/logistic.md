---
title: "Logistic regression"
part: 1
tier: full
status: published
tour: true
map-parent: linear
question: "When may the number that a linear classifier prints be read as a probability?"
essence: "Logistic regression takes a linear score of the features to be the log odds of a yes or no label and fits it by maximum likelihood. Its output is a probability only to the extent that the log odds really are linear and the data are plentiful for the number of features."
graph-edges:
  needs: [linear, mle, gradients]
  fixes:
    - { to: linear, why: "A line fitted to yes or no labels can predict values below 0 or above 1. Passing the linear score through a sigmoid keeps every prediction between them.", source: cs229 }
research:
  pack: true
  sources: [bishop, cramer02, candes-sur, sur-candes, guo17, niculescu05, minderer21, bai21, gneiting07, buja05, efron75, ngjordan, kingzeng01, owen07, minka03, isl, cs229]
---

## Topics

- over: Least squares on binary labels
- history: Growth curves, probits and logits
- odds: Log odds as the linear quantity
- loss: Maximum likelihood and the log loss
- existence: Existence, uniqueness and the score equations (main result)
- newton: Newton's method as reweighted least squares
- estimand: What the fit estimates
- calibration: Calibration and how to repair it
- dimension: When features are comparable in number to examples
- coefficients: Odds ratios, offsets and class imbalance
- rivals: Generative fits, probit and hinge
- limits: Limits and open questions
- reuse: The log loss with other scores

## Appendix

- appendix-entropy: the maximum entropy form
- appendix-collapsibility: an omitted independent feature

## Left to other chapters

- linear: least squares on a numeric target
- softmax: more than two classes
- discriminative-generative: fitting the conditional against fitting the class densities
- svm: the hinge loss and the drift to the maximum margin
- temperature: the gradient and limits of a softmax temperature
- interpretability: linear probes of a network
- siglip: the sigmoid loss on image and caption pairs
- reward-models: the log loss on a difference of learned rewards
