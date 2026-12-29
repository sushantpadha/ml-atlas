# Foundations frames

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

### cross-entropy

**Essence.** The log loss charges a forecast q the amount -log q(x) when x occurs. Its mean under p equals H(p) + KL(p||q), so minimising it over a model family finds the member closest to p in KL, and no choice of q can go below H(p).

**Question.** The student can fit a line by squared error, but cannot say what loss a predicted distribution deserves, or what a fitted model estimates when the family is wrong.

**Main result.** For p, q on a countable set with H(p) finite, E_p[-log q(X)] = H(p) + KL(p||q) >= H(p), with equality iff q = p. It is infinite if q(x) = 0 where p(x) > 0. Proof: add and subtract log p, then use log u <= u - 1. Corollary: with p the empirical distribution, maximum likelihood is KL projection onto the family.

**Sections.**
1. *Introduction and history.* Fisher's likelihood, Shannon's entropy, Good's log score, Kullback and Leibler.
2. *Scoring a probabilistic forecast.* Linear score q(x) is the natural first proposal and rewards overconfidence. Asking for honesty and locality leads to the logarithm.
3. *Entropy as the least expected cost.* Gives the floor a meaning: code lengths, Kraft's inequality, the bound within one bit.
4. *The decomposition and Gibbs' inequality.* Main result. The excess over the floor is KL.
5. *Maximum likelihood as KL projection.* Replaces p by data. Gaussian noise gives squared error, Bernoulli gives the logistic loss.
6. *Conditional models and misspecification.* Averages over inputs. The limit is the KL-closest member, not the truth.
7. *Direction and support of KL.* Projection has a direction: forward covers mass, reverse seeks modes.
8. *Finite samples and priors.* The empirical minimiser can assign zero to unseen events. A prior adds a penalty (MAP).
9. *Evidence.* Perplexity, compression by language models, squared loss as rival.
10. *Limits.* Unbounded loss, label noise, densities.

**Appendix.** Proof that locality forces the logarithm, differential entropy, Shannon's axioms, mutual information.

**Neighbours.** `logistic` owns calibration and proper scoring for binary fits. `softmax` owns logits, p - t and label smoothing. `ridge` owns the Gaussian prior. `reverse-kl` owns constrained fits. Covers `entropy` and `kl` fully, `priors-map` briefly. `mle` needs its own survey for consistency, Fisher information, efficiency and sandwich variance.

**Sources.**
- Murphy `pml-book`, 4.2.2 p. 138, 6.1.2 p. 239, 6.2.5-6.2.6 pp. 245-246: derivation and direction.
- Bishop `bishop-web`, 1.6-1.6.1 pp. 68-77: coding and KL.
- Shalev-Shwartz and Ben-David `understanding-...`, 24.1.2 p. 345: the decomposition as true risk.
- `shannon48`, Theorem 2 p. 11, Theorem 9 p. 16: original.
- `gneiting07`, p. 8: theory, log score as the proper local score, failure of the linear score.
- `deletang23`, pp. 1-3: later test through compression.
- `hui-belkin`, pp. 1-2: squared loss is competitive (22 of 28 tasks).

**Open points.**
- Locality theorem: check Bernardo's conditions. It is empty for two outcomes, where every score is local, so state it for three or more.
- Kullback and Leibler (1951), Good (1952) and White (1982) were not opened. Credit for "cross-entropy" as a name is unverified.
- Hui and Belkin rescale the squared loss for many classes. Report that with the count.
- Likely mistakes: calling KL a distance, calling training loss an estimate of H(p), mixing bits with nats.

### sgd

**Essence.** A sampled gradient is right on average and costs B examples in place of n. The step size then sets both the speed of progress and the level at which noise stops it, so a training schedule is a way of trading one against the other.

**Question.** The student can descend a full gradient, but cannot say why a noisy one suffices, where it stalls, or what batch size and decay do.

**Main result.** Let f be L-smooth and mu-strongly convex, with independent unbiased gradients of variance at most sigma^2/B. For constant 0 < eta <= 1/L,
E[f(w_k) - f*] <= (1 - eta mu)^k (f(w_0) - f*) + eta L sigma^2 / (2 mu B).
Proof: descent lemma in expectation, then ||grad f||^2 >= 2 mu (f - f*), then unroll. With eta_k of order 1/k the error is O(1/k).

**Sections.**
1. *Introduction and history.* Robbins and Monro 1951, the perceptron and LMS era, Bottou's large-scale argument.
2. *Unbiased gradient estimates.* Variance sigma^2/B, sampling with and without replacement.
3. *One noisy step.* Splits expected progress into a gain linear in eta and a noise loss quadratic in eta.
4. *Convergence and the noise floor.* Main result, with a one-dimensional quadratic solved exactly.
5. *Step-size decay.* The floor is proportional to eta, so lowering eta is the remedy. Robbins-Monro conditions, step and cosine schedules, averaging.
6. *Batch size.* The floor depends on eta/B, which suggests linear scaling. The cap eta <= 1/L ends it.
7. *Total cost against full gradient descent.* n log(1/eps) against 1/eps.
8. *Momentum.* With noise handled, the remaining cost is conditioning: kappa becomes sqrt(kappa) on quadratics.
9. *Nonconvex objectives.* Only small average gradient norm is guaranteed.
10. *Evidence.* Large-batch experiments.
11. *Limits.* What the bound omits: generalisation, heavy tails, coordinate scales, which lead to `adam`.

**Appendix.** 1/k proof, Polyak averaging, heavy-ball spectral proof, variance reduction, nonconvex proof.

**Neighbours.** `gradients` owns the descent lemma, norms and `curvature`. `linear` owns gradient descent on least squares. `accumulation` owns microbatches. This anchor covers `momentum` and `decay`. `adam` should be a separate anchor covering `adamw` and `warmup`: its question is the choice of metric, with its own convergence dispute.

**Sources.**
- Bottou, Curtis and Nocedal `bcn18`, Theorem 4.6 pp. 26-27, 4.7 p. 28, minibatch p. 31, 4.8 p. 32, momentum pp. 68-69: main theory.
- Murphy, 8.2.4 p. 317, 8.4 pp. 322-328: standard account.
- Shalev-Shwartz and Ben-David, ch. 14, Theorems 14.8 p. 192 and 14.11 p. 195: convex and averaged versions.
- `robbins-monro`: original.
- `goyal17`, pp. 2-3: linear scaling and warmup.
- `shallue19`, pp. 1, 15-16: test of scaling and its limits.

**Open points.**
- `bcn18` uses a more general second-moment assumption. Our form sets its mu = M_G = 1, M = sigma^2/B. Recheck the algebra.
- The floor is an upper bound. On f = w^2/2 the exact value is eta sigma^2/(2(2 - eta)), about half of it (ours, simulated at eta = 0.1).
- sqrt(kappa) for heavy ball holds for quadratics. Do not extend it to all strongly convex f or to noisy gradients.
- Claims that small batches generalise better are disputed. `shallue19` finds no evidence that larger batches hurt.

### backprop

**Essence.** The derivative of a scalar output with respect to an intermediate value is the sum, over the operations that use it, of their own derivatives times a local slope. Visiting the graph once in reverse therefore yields every partial derivative, at a small multiple of the cost of one evaluation, provided the forward values are still available.

**Question.** The student can apply the chain rule to a chain of layers, but not to shared values, and cannot bound the cost or say what must be stored.

**Main result.** Let a program compute v_1,...,v_m in topological order from differentiable elementary operations, with scalar output v_m. Set vbar_m = 1 and vbar_i = sum over consumers j of vbar_j dv_j/dv_i. Then vbar_i = dv_m/dv_i for all i, and the sweep visits each edge once, so its cost is at most omega times the forward cost, with omega fixed by the operation set. Proof: reverse induction, perturbing v_i and holding other earlier values fixed. The sum over paths gives a second view.

**Sections.**
1. *Introduction and history.* Control theory, Linnainmaa, Werbos, Speelpenning, Rumelhart, Hinton and Williams.
2. *Programs as computational graphs.* Makes "intermediate value" precise. Expanding all paths is the natural attempt and grows exponentially.
3. *Forward and reverse accumulation.* The two orders of one Jacobian product: JVP costs one pass per input, VJP one per output.
4. *The adjoint recursion.* Main result and proof, on a small graph with a shared node.
5. *Backpropagation in a multilayer network.* Matrix form, batched, with shapes. Weight gradients are outer products.
6. *Operation count.* The bound, and why Jacobians with many outputs are not cheap.
7. *Memory and checkpointing.* The recursion needs forward values. Segments of length sqrt(n) store O(sqrt(n)) for one extra forward pass.
8. *Automatic differentiation systems.* Tape against source transformation, custom rules, Hessian-vector products.
9. *Evidence.* Measured gradient-to-forward time and memory, gradient checks.
10. *Limits.* Discrete choices, kinks, truncated recurrences, biological plausibility.

**Appendix.** Convolution and normalisation VJPs, logarithmic checkpointing, NP-hardness of optimal accumulation, implicit differentiation.

**Neighbours.** `gradients` counts cost for a chain of layers and owns finite differences and kinks. This chapter proves the graph version. `initialisation` owns the size of the products. Covers `chain` and `checkpointing`. The table also gives `chain` to `gradients`: assign it here.

**Sources.**
- Murphy, 13.3 pp. 468-476: both modes, VJPs, graphs.
- Bishop, 5.3 pp. 261-268, efficiency p. 266: classical derivation and O(W) count.
- `rhw86`: original popular paper.
- `griewank-who`, pp. 1-3 history, pp. 8-9 cost and memory: theory and credit.
- `baydin-ad`: survey of systems.
- `chen-sublinear`, pp. 4-6, 8: checkpointing.

**Open points.**
- Credit is disputed. Separate reverse accumulation (Linnainmaa), its use in networks (Werbos) and the demonstration of learned features (1986). `linnainmaa76`, `werbos-roots` and `baur-strassen83` hold HTML error pages, so fetch real copies.
- `rhw86` has no text layer beyond the footer. OCR it.
- Fix omega with its operation set before quoting a number, since 3, 4 and 5 all circulate.
- sqrt(n) assumes equal layers in a chain.
- Likely mistakes: overwriting where a shared node must add, equating backprop with gradient descent.

### initialisation

**Essence.** A deep network multiplies signals and gradients by one random factor per layer, so any mean factor other than one compounds exponentially with depth. Initialisation chooses the weight variance that makes the factor one. Residual connections and normalisation reduce the dependence on that choice.

**Question.** The student can compute every gradient, but cannot predict why a 30-layer network receives none of useful size before its first update.

**Main result.** For layers h^l = W^l phi(h^(l-1)) + b^l with independent Gaussian weights of variance sigma_w^2/n and biases of variance sigma_b^2, as width grows the mean squared preactivation obeys q^l = sigma_w^2 E[phi(sqrt(q^(l-1)) z)^2] + sigma_b^2, with z standard normal. Squared gradients scale per layer by chi = sigma_w^2 E[phi'(sqrt(q) z)^2]. Depth is harmless only near chi = 1. For ReLU without bias both factors are sigma_w^2/2, giving variance 2/n. Proof: condition on the previous layer, whose outputs make h^l Gaussian, then apply the law of large numbers.

**Sections.**
1. *Introduction and history.* Hochreiter, Bengio, pretraining, Glorot and Bengio, He.
2. *Symmetry and random weights.* Zero or equal weights keep units identical, so weights must be random. The scale remains.
3. *Variance propagation in linear layers.* Fan-in, fan-out and Glorot's compromise.
4. *Activation functions.* Nonlinearity changes the factor: saturation for sigmoid and tanh, one half for ReLU.
5. *The mean-field recursion and criticality.* Main result, and correlation between two inputs.
6. *Finite width.* The mean can be right while single networks fluctuate, with log variance near 5L/n for ReLU.
7. *Residual connections.* Changes the factor to 1 + alpha^2, so alpha^2 of order 1/L suffices.
8. *Normalisation.* Resets scale at every step, where initialisation acts only at step zero.
9. *Evidence.* Depth experiments, and the degradation that good scaling did not remove.
10. *Limits.* Training leaves the random regime. Width scaling of learning rates.

**Appendix.** Correlation map proof, orthogonal weights and dynamical isometry, convolutional fan counts, 5L/n derivation, muP.

**Neighbours.** `gradients` owns the norm bound on long Jacobian products. `ntk` owns the infinite-width kernel and lazy training. `block` owns pre-norm and `rmsnorm`. Covers `activations` and `residual`. Normalisation needs its own survey, anchored at `batchnorm` with `layernorm`: covariate shift, smoothness, scale invariance and batch dependence concern training. Keep one section here.

**Sources.**
- Murphy, 13.4.2-13.4.5 pp. 477-483, 14.2.4 pp. 506-507: standard account.
- Bishop predates this topic. Use 5.2-5.3 only for symmetry and notation.
- `glorot10`, 4.2 eqs. 8-12 pp. 4-5: original variance argument.
- `he15`, 2.2 eqs. 5-14 pp. 3-4, figs. 2-3 pp. 5-6: ReLU case and depth test.
- `poole16`, eqs. 2-7 pp. 2-4, and `schoenholz17`, eqs. 5, 14-16 pp. 3, 6-7: theory.
- `resnet`, p. 1 and table 2 p. 5: degradation.
- `santurkar18`, pp. 1-3: challenge to covariate shift.

**Open points.**
- The gradient recursion assumes backward weights independent of forward ones (`schoenholz17` p. 6). Find the later justification and state the condition.
- 5L/n is ours, for i.i.d. Gaussian ReLU layers. Simulation gave 2.6 at n = 100, L = 50 against 2.5, and 0.63 at n = 400 against 0.625. Find the published form (Hanin, not opened).
- `resnet` p. 5 argues plain networks did not suffer vanishing gradients, so do not credit residuals to that alone.
- He et al. (pp. 5-6) show Glorot scaling converging at 22 layers and stalling at 30. Report both.

### generalisation

**Essence.** Training error is a biased estimate of future error because the same sample chose the model. The size of the bias is governed by how many models the sample could have chosen among, or by how much the choice depends on any one example.

**Question.** The student can minimise a training loss, but cannot say how far the result can be trusted on new data, or how much a reused test set still proves.

**Main result.** Let a loss lie in [0,1] and let H be a finite set of k predictors fixed independently of n i.i.d. examples. With probability at least 1 - delta, every h in H satisfies |R(h) - Rhat(h)| <= sqrt(log(2k/delta)/(2n)). Proof: Hoeffding for one h, then a union bound. One statement covers a test set (k = 1), a validation search (k configurations) and a finite class. At n = 10,000 and delta = 0.05 the bound is 0.014 for k = 1 and 0.023 for k = 1,000 (ours).

**Sections.**
1. *Introduction and history.* Model, loss and optimiser as empirical risk minimisation. Vapnik and Chervonenkis, Valiant.
2. *Error of a fixed predictor.* Held-out data, Hoeffding, confidence intervals.
3. *Selection and uniform convergence.* The choice breaks independence. Main result, validation, cross-validation.
4. *Infinite classes.* k is infinite, so count behaviours on the sample: Rademacher complexity by symmetrisation, VC dimension as a corollary.
5. *Stability and regularisation.* A second route that inspects the algorithm: the expected gap equals average replace-one sensitivity, and an L2 penalty bounds it.
6. *Bias and variance.* Bounds are worst case. Averaging over training sets splits squared error exactly.
7. *Interpolation and double descent.* Zero training error with good test error contradicts the usual reading of 4 and 6, not the theorems.
8. *Evidence.* Random labels, and new test sets for CIFAR-10 and ImageNet.
9. *Limits.* Dependence, distribution shift, adaptive reuse, vacuous bounds.

**Appendix.** McDiarmid and the full Rademacher proof, Sauer's lemma, no free lunch, PAC-Bayes, adaptive data analysis.

**Neighbours.** `linear` proves the peak at d = B and minimum-norm interpolation: state and link. `ridge` owns shrinkage. `svm` owns margins and the leave-one-out bound. `kernels` and `ntk` own their function spaces. Covers `recipe` (section 1), `bias-variance-tradeoff`, `double-descent` and the theory of `regularisation`. Dropout, early stopping and augmentation stay in the satellite.

**Sources.**
- Shalev-Shwartz and Ben-David, Corollary 4.6 p. 57, Theorems 11.1-11.2 pp. 146-147, 13.2 p. 174, Corollary 13.6 p. 177, Theorem 26.5 p. 378: the theory.
- Murphy, 5.4 pp. 223-228: compact version.
- Bishop, 3.2 pp. 167-171, and ISLP `islp_website`, 2.2.2 p. 41, 10.8 pp. 439-440: bias-variance, double descent.
- `zhang17`, pp. 1-4: random labels.
- `nagarajan19`, Theorem 3.1 p. 7: uniform convergence can fail.
- `recht19`, pp. 1-4: replication and three-way split of the drop.
- `belkin-dd`, pp. 3-7: double descent.
- Vapnik and Chervonenkis (1971), not opened: original.

**Open points.**
- Validation candidates must be fixed before the validation set is used. Under adaptive tuning k is not the number of trials, so the 0.023 example does not apply. Add the adaptive bound.
- `nagarajan19` concerns two-sided bounds in constructed settings. Do not write that uniform convergence fails for all deep networks.
- `recht19` attributes most of the drop to distribution shift, and this is an inference.
- ESL is missing: `.sources/esl/esl.pdf` is a 404 page.
- Likely mistake: treating the bias-variance curve as a theorem.
