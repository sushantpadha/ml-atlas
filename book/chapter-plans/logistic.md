---
title: "Logistic regression"
part: 1
tier: full
status: reviewed
tour: true
map-parent: linear
question: "How can a linear score predict a binary probability?"
essence: "Pass the score through a sigmoid and fit it with Bernoulli negative log likelihood."
graph-edges:
  needs: [linear, mle, gradients]
  generalises:
    - { to: linear, why: "Logistic regression passes the linear score through a sigmoid to model binary probabilities." }
research:
  pack: true
  sources: [bishop, cramer02, candes-sur, sur-candes, guo17, niculescu05, minderer21, bai21, gneiting07, buja05, efron75, ngjordan, kingzeng01, owen07, minka03, isl, cs229]
---

## Topics

- over: Least squares on binary labels
- history: Growth curves, probits and logits
- odds: Log odds as the linear quantity
- loss: Maximum likelihood and the log loss
- existence: Existence, uniqueness and the score equations
- newton: Newton's method as reweighted least squares
- estimand: What the fit estimates
- calibration: Calibration and how to repair it
- dimension: When features are comparable in number to examples
- coefficients: Odds ratios, offsets and class imbalance
- rivals: Generative fits, probit and hinge
- limits: Limits and open questions
- reuse: The log loss with other scores
- appendix-entropy: Appendix: the maximum entropy form
- appendix-collapsibility: Appendix: an omitted independent feature

## Old plan, to trim

- **Essence.** Logistic regression assumes that the log odds are linear in the features. Its output is a probability to the extent that this assumption holds and the data are plentiful for the number of features.
- **Question.** When may the number that a linear classifier prints be read as a probability?
- **Main result.** The loss is strictly convex for full column rank. A minimiser exists exactly when no hyperplane separates the classes, even weakly, and at it the fitted probabilities reproduce every feature-weighted count of the labels.
- **Sections.**
  1. Introduction and history: the growth curve, probit, logit, and Cox.
  2. Log odds as the linear quantity: Bayes' rule with Gaussian classes.
  3. Maximum likelihood and the log loss, against squared error after the sigmoid.
  4. Existence, uniqueness and the score equations: the main result.
  5. Newton's method as reweighted least squares.
  6. The population minimiser and proper scoring rules: what the fit estimates.
  7. Calibration, with Platt and temperature scaling.
  8. The proportional high-dimensional regime.
  9. Odds ratios, intercepts and class imbalance.
  10. Comparison with generative fitting, probit and the hinge loss.
  11. Limits and open questions.
- **Appendix.** The maximum-entropy dual, non-collapsibility of the odds ratio, and the high-dimensional equations.
- **Neighbours.** `svm` owns the hinge loss and the drift to the maximum margin. `softmax` owns K classes. `discriminative-generative` owns that framing.
- **From the owner's notes.** Keep score, predicted probability and decision apart from the start. Section 6 can add the Bayes decision rule with a reject option (predict only when the top probability exceeds 1 - reject cost / error cost), and section 9 why ROC curves mislead under heavy imbalance.
