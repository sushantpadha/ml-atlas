# Foundations frames, second part

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

### adam

**Essence.** Adam divides an average of recent gradients by their recent root mean square, coordinate by coordinate. The gradient's units cancel, so the learning rate alpha sets how far a weight moves, and the consistency of the gradient's sign sets how much of that distance is used.

**Question.** The student can choose one step size for all weights, but cannot handle gradient scales that differ by orders of magnitude, or say what normalising them loses.

**Main result.** Let m_t and v_t be exponential averages of g and g^2 from zero, with beta1^2 < beta2, eps = 0 and v_t > 0. Multiplying a coordinate's whole gradient sequence by c > 0 leaves its updates unchanged. For large t each update is at most alpha (1 - beta1)/sqrt((1 - beta2)(1 - beta1^2/beta2)), which is 7.27 alpha at the defaults. A constant gradient gives exactly alpha, and zero-mean independent noise about 0.23 alpha in root mean square (ours). Proof: homogeneity, then Cauchy-Schwarz on the two weighted sums.

**Sections.**
1. *Introduction and history.* AdaGrad for sparse features, RMSProp in lecture notes, Adam.
2. *Diagonal preconditioning.* One step size fails on unequal scales. AdaGrad's sum repairs this, but its rates only shrink.
3. *Moment estimates and bias correction.* Forgetting keeps steps alive. Starting from zero biases both averages by 1 - beta^t.
4. *Scale invariance and the step bound.* Main result.
5. *Signal, noise and curvature.* Noise shortens steps. v is a second moment, not a Hessian.
6. *Failure of convergence.* The ratio is not an unbiased gradient. With beta2 = 0 it is the sign: a gradient of C with probability 1/3 and -1 otherwise has positive mean for C > 2, yet the average step goes uphill. AMSGrad, and convergence for large beta2.
7. *Decoupled weight decay.* An L2 term is normalised too, so weights with large gradients decay less. AdamW decays outside the ratio.
8. *Warmup.* At t = 1 every coordinate moves by alpha on one sample. Rival accounts: post-norm gradients, large batches.
9. *Evidence.* Language models and rare classes.
10. *Variants.* RAdam, Adafactor, Shampoo, with memory costs.
11. *Limits.* Noise steps do not vanish, so decay is still needed.

**Appendix.** The Reddi construction, AMSGrad's regret bound, RAdam's variance formula.

**Neighbours.** `gradients` owns steepest descent under a norm, including sign descent. `sgd` owns momentum, schedules and linear scaling. `mle` owns Fisher information, `batchnorm` decay on scale-invariant weights, `block` pre-norm. Covers `adamw`, `warmup`.

**Sources.**
- Murphy `pml-book`, 8.4.6 pp. 328-331, warmup p. 326: standard account. Bishop predates it.
- `adam`, 2.1 pp. 2-3, section 3 p. 3, Theorem 4.1 p. 4: original.
- `amsgrad`, Theorems 1-3 pp. 4-5: theory, and the error in Adam's proof.
- `adam-converge`, p. 2, Theorem 3.1 p. 6: reply.
- `adamw`, Propositions 1-3 pp. 2-4, figs. 1-2 pp. 5-6: decay.
- `radam`, pp. 3-4, against `prenorm`, pp. 4-6: rival accounts of warmup.
- `kunstner24`, pp. 1, 4, Theorem 3 p. 8: later explanation.

**Open points.**
- `adam` pp. 2-3 states a bound of 3.16 alpha, reached by a single spike. Gradients growing by beta2/beta1 = 1.11 per step approach 7.27 alpha (ours, simulated). The paper also says "approximately bounded", so recheck before calling it wrong.
- Order of quantifiers: Reddi et al. choose the problem after the betas. Zhang et al. fix the problem, need large beta2, and in general reach only a neighbourhood.
- Invariance is to gradient scale, not to reparametrisation of w, and eps breaks it.
- `adamw` does not multiply decay by alpha. Check PyTorch.
- `prenorm` finds that SGD needs warmup too, against RAdam.
- AdaGrad, RMSProp, Adafactor and Shampoo not opened.

### batchnorm

**Essence.** Normalisation divides activations by a statistic of those activations, so the loss no longer depends on the length of the weights that produce them. The length then acts only as a hidden step size. Batch and layer normalisation differ in which entries share the statistic, and so in whether examples influence each other.

**Question.** The student can choose a good scale at step zero, but cannot say what happens when the scale is reset at every step of training, or why that helps.

**Main result.** Let L(aw) = L(w) for all a > 0, with L differentiable at w != 0 (so eps = 0). Then w'grad L(w) = 0 and grad L(aw) = grad L(w)/a. A gradient step therefore gives ||w_new||^2 = ||w||^2 + eta^2 ||grad L(w)||^2, and the direction w/||w|| moves as if with step eta/||w||^2. Proof: differentiate L(aw) = L(w) in a, then in w, and apply Pythagoras. With weight decay lambda, eta lambda << 1 and mean squared gradient G^2 on the unit sphere, the norm settles near ||w||^2 = G sqrt(eta/(2 lambda)), so the effective step is sqrt(2 eta lambda)/G.

**Sections.**
1. *Introduction and history.* Input whitening, Ioffe and Szegedy, layer normalisation for recurrent networks.
2. *The batch normalising transform.* Standardise, then restore scale and shift. Normalising outside the gradient step is the natural first design, and it lets a bias grow while the loss stands still.
3. *The backward pass.* Differentiating through the statistics removes the gradient's components along the constant vector and the normalised activations.
4. *Scale invariance and the effective step size.* Main result: the same projection seen from the weights.
5. *Weight decay under normalisation.* Growth alone would stop learning. Decay balances it, and so sets the step size.
6. *The covariate shift hypothesis.* The inventors' explanation, and the experiment that injects shift yet keeps the benefit.
7. *Smoothness of the loss.* The proposed replacement.
8. *Dependence on the batch.* Training and inference compute different functions, and small batches give noisy statistics.
9. *Layer normalisation.* Changing the axis removes that dependence. Table of batch, layer, instance and group norm.
10. *Evidence.* Fewer steps, and networks without normalisation.
11. *Limits.* No single accepted explanation.

**Appendix.** Full backward pass, norm equilibrium proof, weight normalisation.

**Neighbours.** `initialisation` owns signal scale at step zero and residual scaling. `block` owns pre-norm, post-norm and `rmsnorm`. `adam` owns decoupled decay and warmup. Derive the normalisation VJPs here, not in `backprop`. Covers `layernorm`.

**Sources.**
- Murphy `pml-book`, 14.2.4 pp. 507-509: standard account. Bishop predates it.
- `batchnorm`, p. 2 (drifting bias), pp. 3-4 (algorithms), p. 5 (scale), p. 7 (14 times fewer steps): original.
- `layernorm`, eq. 3 p. 2, table 1 and eq. 6 p. 4: original and invariances.
- `arora-bn`, Lemma 2.2 p. 4, results pp. 2-3: theory for the main result.
- `laarhoven17`, pp. 3-5, and `smd`, Theorem 1 p. 5: decay and equilibrium.
- `santurkar18`, figs. 1-4 pp. 2-5, Theorems 4.1-4.4 p. 8: test and rival theory.
- `nfnet`, pp. 1-4, and `zhu-nonorm`, pp. 1-5: replacements.

**Open points.**
- Invariance holds per neuron for batch norm, but only for the whole matrix for layer norm on its output. A pre-norm transformer normalises the input of a block, so its weights are not scale-invariant (`layernorm` p. 4) and sections 4-5 do not transfer.
- The equilibrium assumes plain SGD and constant G. Our simulation gave ||w||^2 = 7.03 against 7.07. Momentum and Adam change it.
- Santurkar's Theorem 4.1 has a factor gamma^2/sigma^2 and concerns one layer's activations. Smoothness follows only if that factor is not large.
- The noise experiment refutes stable moments as the cause, not every notion of covariate shift.

### mle

**Essence.** The maximum likelihood estimate is the root of an average score. Near its limit it therefore errs like a sample mean, with a variance set by the score's variance and the log likelihood's curvature. These two are the same matrix, the Fisher information, when the model is correct, and then no regular estimator does better in large samples.

**Question.** The student can minimise log loss, but cannot say whether the parameters approach anything, how far off they are at n examples, or whether another method would do better.

**Main result.** Let x_1,...,x_n be i.i.d. from p, and let theta* be the unique, interior minimiser of E_p[-log q_theta(x)]. Assume theta_hat -> theta* in probability, log q_theta is twice continuously differentiable with an integrable bound on its Hessian near theta*, H = E_p[-hess log q_theta*] is positive definite and J = Cov_p(grad log q_theta*) is finite. Then sqrt(n)(theta_hat - theta*) -> N(0, H^-1 J H^-1). If p = q_theta* and differentiation passes through the integral, H = J = I(theta*) and the variance is I^-1. Proof: expand the score at theta*, then use the central limit theorem for the score and the law of large numbers for its derivative.

**Sections.**
1. *Introduction and history.* Lagrange to Gauss, Fisher 1912-1925, Hotelling's failed proof, Wald, Cramer and Rao, Hodges.
2. *Identifiability and consistency.* The population target comes from `cross-entropy`. Uniform convergence carries its minimiser to the sample.
3. *The score and Fisher information.* Consistency gives no rate. The score's variance equals expected curvature and the local curvature of KL.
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
- Ours, 20,000 simulations at n = 400 for section 6: nominal 95% intervals covered 83.6% from the model and 95.2% from the sandwich. The target is theta*, not a true parameter.
