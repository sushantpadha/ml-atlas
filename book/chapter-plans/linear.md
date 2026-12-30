---
title: "Linear regression"
part: 1
tier: full
status: reviewed
tour: true
map-parent: recipe
question: "How do we predict a continuous target from measured features?"
essence: "Fit a weighted sum of features by minimizing squared prediction error."
graph-edges:
  needs: [recipe, matmul, variance]
  sameIdea:
    - { to: projections, why: "The fitted values are the shadow of the targets on the sheet spanned by the features." }
research:
  pack: true
  sources: [bishop, cs229, linreg, legendre05, gauss09, stigler81, convexbook, ridgeless]
---

## Topics

- line: Fitting a line to three observations
- right-angle: The normal equations
- meaning: Interpreting a weight
- two-ways: Direct and iterative solution
- everywhere: Uses inside networks, and limits

## Old plan, to trim

- **Essence.** Least squares projects the targets onto the space the features span. The projection is always unique, and the weights are unique only when the features are linearly independent.
- **Question.** When no weights satisfy every equation Xw = y, which weights should we pick, and what are they worth?
- **Main result.** The complete set of least-squares solutions, for X of any rank: w is a minimiser exactly when X'Xw = X'y, and the minimisers are the pseudoinverse solution plus the null space of X. The proof is one use of Pythagoras.
- **Sections.**
  1. Introduction and history: Legendre, Gauss and the priority dispute, then Galton.
  2. Model and notation.
  3. The set of least-squares solutions: the main result and its SVD form.
  4. Statistical justification: Gaussian likelihood, then Gauss-Markov without it.
  5. Misspecification and the best linear predictor.
  6. Conditioning and collinearity: normal equations against QR and SVD.
  7. Gradient descent and its implicit bias.
  8. Overparameterised regression: minimum-norm interpolation.
  9. Leverage and outliers.
  10. Interpretation of coefficients, and why they are not causal effects.
  11. Limits and open questions.
- **Appendix.** The Gauss-Markov proof, standard errors of a weight, and convergence rates per singular direction.
- **Neighbours.** `ridge` and `lasso` own penalties, `double-descent` the test error peak, and `bias-variance-tradeoff` the decomposition.
