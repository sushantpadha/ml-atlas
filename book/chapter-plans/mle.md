---
title: "Maximum likelihood"
part: 0
tier: full
status: reviewed
tour: true
map-parent: cross-entropy
question: "How do we fit model parameters to observed examples?"
essence: "Choose parameters that maximize the observed data's probability or density, equivalently minimize negative log likelihood."
graph-edges:
  needs: [cross-entropy, sampling]
research:
  pack: true
  sources: [fisher-mle, stigler-mle, bishop, freedman-mle-sandwich, kunstner-fisher]
---

## Topics

- introduction: Introduction and history
- likelihood: The likelihood function and the estimator
- consistency: Consistency of the estimator
- score: The score and the Fisher information
- asymptotics: Asymptotic distribution of the estimator
- misspecification: Estimation under a misspecified model
- bounds: Information bounds and efficiency
- intervals: Standard errors and confidence intervals
- failures: Failures of the regularity conditions
- evidence: Coverage and standard errors in practice
- limits: Limits and open questions
- metric: Appendix: Fisher information as a metric
- convex: Appendix: Consistency for convex losses
- matrix: Appendix: The matrix information bound
- quadratic: Appendix: Quadratic log likelihoods

## Old plan, to trim

**Essence.** At an interior maximum, the sample average score is zero, so the estimator's first-order error is the fluctuation of that average scaled by the inverse expected curvature. When the model is correct and the information identity holds, score covariance and expected curvature coincide, reducing the sandwich variance to inverse Fisher information.

**Question.** The student can minimise log loss, but cannot say whether the parameters approach anything, how far off they are at n examples, or whether another method would do better.

**Main result.** Let x_1,...,x_n be i.i.d. from p, and let theta* be the unique, interior minimiser of E_p[-log q_theta(x)]. Assume theta_hat -> theta* in probability, log q_theta is twice continuously differentiable with an integrable bound on its Hessian near theta*, H = E_p[-hess log q_theta*] is positive definite and J = Cov_p(grad log q_theta*) is finite. Then sqrt(n)(theta_hat - theta*) -> N(0, H^-1 J H^-1). If p = q_theta* and differentiation passes through the integral, H = J = I(theta*) and the variance is I^-1. Proof: expand the score at theta*, then use the central limit theorem for the score and the law of large numbers for its derivative.

**Sections.**
1. *Introduction and history.* Lagrange to Gauss, Fisher 1912-1925, Hotelling's failed proof, Wald, Cramer and Rao, Hodges.
2. *Identifiability and consistency.* The population target comes from `cross-entropy`. Uniform convergence carries its minimiser to the sample.
3. *The score and Fisher information.* Consistency gives no rate. For a correctly specified model under regularity conditions, the score covariance equals expected curvature and the local curvature of KL. Equality alone does not establish correct specification.
4. *Asymptotic normality.* Main result, with Bernoulli and Gaussian examples.
5. *The information bound and efficiency.* Cauchy-Schwarz bounds unbiased estimators. Hodges' estimator shows why the asymptotic claim needs regularity.
6. *Misspecification.* H and J separate. An exponential model fitted to Gamma(1/2, 2) data has true variance 2 and claims 1.
7. *Standard errors and intervals.* Inverse Hessian, sandwich and bootstrap estimate the variance.
8. *Fisher information in optimisation.* The same matrix as a metric: natural gradient, and why squared training gradients are not it.
9. *Failures of regularity.* Boundary maxima, unbounded mixture likelihoods, parameters that grow with n (Neyman-Scott estimates sigma^2/2).
10. *Evidence.* Interval coverage, and logistic regression against discriminant analysis.
11. *Limits.* Deep networks are not identifiable and have singular information.

**Appendix.** Wald's consistency proof, the matrix information bound, likelihood ratio tests.

**Neighbours.** `cross-entropy` owns likelihood as KL projection and MAP. `linear` owns Gauss-Markov and the least-squares case. `logistic` owns existence, separation and the proportional regime. `discriminative-generative` owns the full Efron comparison.

**Sources.**
- Murphy `pml-book`, 4.7.2 pp. 185-186, 4.7.6 pp. 189-191: standard account without proofs.
- Bishop `bishop-web`, 1.2.4 pp. 47-48: biased variance estimate.
- Shalev-Shwartz and Ben-David `understanding-...`, 24.1 pp. 343-345: likelihood as risk.
- `stigler-mle`, pp. 2, 4-9, 16: history and counterexamples.
- `geyer-mle`, appendix C pp. 20-22: conditions and proof, correct model.
- `stats311`, 15.1-15.2 pp. 379-381, 16.5.1 p. 398: information, bound, proof sketch.
- `buja-models`, pp. 2, 14-17: sandwich for least squares.
- `efron75`, p. 3: relative efficiency 0.641 at separation 3 and 0.343 at 4.
- `kunstner-fisher`, pp. 3-5: empirical Fisher.

**Open points.**
- No opened source proves the misspecified theorem in general. White (1982), Huber (1967) and Fisher (1922) were not opened.
- Murphy p. 190 joins the finite-sample bound for unbiased estimators to the asymptotic optimality of a possibly biased one. Keep them apart. His "empirical" Fisher (p. 185) is the observed Hessian, not squared gradients.
- Ours, 20,000 simulations at n = 400 for section 6: nominal 95% intervals covered 83.5% from the model and 94.7% from the sandwich. The target is theta*, not a true parameter.

**Pack notes.** For continuous observations, maximise the product of densities at the observed values. State the efficiency claim for a locally asymptotically normal experiment with nonsingular information and a regular estimator. See the convolution theorem in Hájek (1970), pp. 324-325, recorded in the pack. The coverage comparison at sample size 400 gives 83.5% by exact calculation and 94.7% by simulation for the two interval constructions in the pack.

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

**Essence.** The maximum likelihood estimate is the root of an average score. Near its limit it therefore errs like a sample mean, with a variance set by the score's variance and the log likelihood's curvature. These two are the same matrix, the Fisher information, when the model is correct, and then no regular estimator does better in large samples.
3. *The score and Fisher information.* Consistency gives no rate. The score's variance equals expected curvature and the local curvature of KL.
- Ours, 20,000 simulations at n = 400 for section 6: nominal 95% intervals covered 83.6% from the model and 95.2% from the sandwich. The target is theta*, not a true parameter.
