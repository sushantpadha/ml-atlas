# Chapter spine

The plan for what each chapter contains. `docs/briefs/gather.md` says how entries are made.

## How the book is organised

The graph splits subjects finely, and a survey paper covers what several graph chapters share. So the plan has two kinds of chapter:

- An **anchor** is a full survey paper. It holds the shared argument, the main proof and the history.
- A **satellite** keeps its page, and its anchor covers the core of it. It is written later, as a short paper on what is specific to it, and links back for the rest.

Each fact has one home. When two anchors need the same result, the one listed first in the table proves it, and the other states it and links.

Status: **written**, **packed** (framed, content collected), **framed**, or blank.

| Cluster | Anchor | Covers the core of | Status |
| --- | --- | --- | --- |
| Optimisation and information | `gradients` | `curvature` | packed |
| | `cross-entropy` | `entropy` in part, `kl`, `priors-map` | packed |
| | `mle` | | packed |
| | `sgd` | `momentum`, `decay` | packed |
| | `adam` | `adamw`, `warmup` | packed |
| | `backprop` | `chain`, `checkpointing` | packed |
| | `initialisation` | `activations`, `residual` | packed |
| | `batchnorm` | `layernorm` | packed |
| Classical learning | `linear` | `projections`, `least-squares`, `ridge`, `lasso` | packed |
| | `logistic` | `discriminative-generative`, `gda` | packed |
| | `softmax` | | packed |
| | `svm` | | written |
| | `kernels`, `kernel-approximation`, `ntk` | | written |
| | `generalisation` | `recipe`, `bias-variance-tradeoff`, `double-descent`, `regularisation` in part | packed |
| Transformers | `attention` | `scaling`, `bahdanau-attention`, `kernel-regression` | written |
| | `embeddings` | `tokens`, `tokenisers`, `bpe`, `word2vec` | framed |
| | `positions` | `rope` | packed |
| | `block` | `heads`, `transformer-mlp`, `rmsnorm`, `swiglu` | packed |
| | `gpt` | `bert`, `masks` | packed |
| | `decoding` | `decoder-sampling` | framed |
| | `vit` | `deit` | packed |
| | `kv-cache` | `mqa`, `gqa`, `mla`, `prefill-decode`, `sliding-window` in part | framed |
| | `linear-attention` | `state-space-models`, `hybrids`, `sparse-attention`, `sliding-window` in part | framed |
| | `moe` | `expert-parallel` | framed |
| Scale and reinforcement | `chinchilla` | `kaplan-scaling`, `scaling-after-chinchilla`, `emergence` | framed |
| | `training-compute` | `algorithmic-progress`, `compute-milestones`, `flops-dollar`, `power` | framed |
| | `policy-gradients` | `ppo` | framed |
| | `rlhf` | `sft`, `reward-models`, `constitutional`, `dpo` in part | framed |
| | `test-time-compute` | `chain-of-thought`, `self-consistency`, `verifiers`, `process-rewards`, `search`, `o1-generation` in part | framed |
| | `grpo` | `rlvr`, `r1-generation` in part | framed |
| Contrastive learning | `infonce` | `noise` in part | written |
| | `representation` | `triplet`, `metric-learning`, `simclr`, `moco`, `augmentation`, `dino` | framed |
| | `temperature` | | framed |
| | `clip` | `zero-shot`, `metrics`, `siglip`, `noise` | packed |
| Compression | `soft-labels` | `t-squared`, `families`, `decoupled` | packed |
| | `fitnets` | `transfer`, `relational`, `crd`, `patient` | framed |
| | `affinity` | `clip-kd`, `inheritance`, `stages`, `mobileclip` | packed |
| | `structured` | `redundancy`, `magnitude`, `lottery`, `learned-masks` | packed |
| | `ptq` | `formats`, `qat`, `precision` | |
| | `lora` | `low-rank`, `svd` | |
| | `on-policy` | `sequence-kd`, `reverse-kl`, `traces` | |
| GPUs | `roofline` | `throughput`, `memory`, `bandwidth`, `arithmetic-intensity`, `simt`, `coalescing`, `cpu-gpu`, `warps`, `occupancy`, `profiling` | framed |
| | `gpu-tiled-matmul` | `naive-matmul`, `cache-tiled-matmul`, `shared-memory`, `tensor-cores`, `cuda-kernel`, `cuda-blocks`, `synchronisation` | framed |
| | `flashattention` | the attention tiling chapters, `online-softmax` and the later versions | framed |
| | `zero` | `collectives`, `data-parallel`, `tensor-parallel`, `pipeline-parallel`, `fsdp`, `interconnects` | framed |

Part 8, the TinyCLIP project, follows the starter tasks and keeps its own plan below.

## Anchor entries

<!-- anchors -->

The five entries below are already packed, so they give the framing only. History, proofs, numbers and sources are in `.sources/packs/<id>.md`.

### gradients

- **Essence.** The gradient lists what a small move of each parameter costs, and it becomes a direction only after a norm fixes which moves have the same size. Reverse-mode differentiation returns all n slopes for a small constant times the cost of one evaluation, whatever n is.
- **Question.** To lower one number that depends on a million others, which way should they all move, and what does it cost to find out?
- **Main result.** Steepest descent for a chosen norm: the best first-order decrease over the unit ball is minus the dual norm of the gradient. The proof is the differentiability remainder, uniform over the ball. The second result is the cheap gradient principle, proved in full for a chain of layers.
- **Sections.**
  1. Introduction and history: Cauchy solving equations in 1847, and the many discoverers of reverse mode.
  2. The gradient as a local linear model: n slopes predict every small move.
  3. Steepest descent under a norm: the main result, with the Euclidean, diagonal and max-norm cases.
  4. Step size and the descent lemma: how far the local model can be trusted.
  5. Finite differences and random directions: what estimating the slopes by probing costs.
  6. Reverse mode and the cheap gradient principle.
  7. Memory cost of the backward pass.
  8. Non-differentiable points and what the frameworks return.
  9. Vanishing and exploding gradients: exact slopes that are of no use.
  10. Limits and open questions.
- **Appendix.** The random-direction variance calculation, conservative fields, and the operation counts behind the different constants.
- **Neighbours.** `curvature` owns the Hessian and zigzag, `backprop` the algorithm on a general graph, and `sgd` sampled gradients.

### linear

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

### logistic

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

### softmax

- **Essence.** Softmax is the gradient of the log-sum-exp function. That one fact gives its convex loss, the error signal p - t, and the freedom to shift all scores together.
- **Question.** Why turn K scores into probabilities by exponentiating and normalising, and what does that choice commit you to?
- **Main result.** For the log-partition function A(s): its gradient is p and its Hessian is the covariance diag(p) - pp', with only the shift direction in the null space. Cross-entropy is then the target entropy plus a KL divergence, and is least at t = p. For a linear model the fitted probabilities match the label-weighted feature sums.
- **Sections.**
  1. Introduction and history: Boltzmann and Gibbs, Luce, McFadden, then Bridle's name for it.
  2. The softmax map and its invariances.
  3. Four derivations of the exponential form: maximum entropy, choice axiom, Gumbel noise, Gaussian classes.
  4. The log-partition function and cross-entropy: the main result.
  5. Fitting the linear model: moment matching, existence and separable data.
  6. Numerical evaluation by log-sum-exp.
  7. Large output spaces: hierarchical, sampled and noise-contrastive losses.
  8. Rank limits of the output layer.
  9. Confidence, label smoothing and neural collapse.
  10. Alternatives: independent sigmoids, squared loss and sparse maps.
  11. Classes computed from data, which leads to `infonce` and `clip`.
- **Appendix.** The bound of one half on the Hessian eigenvalues, the sampled-softmax correction, and the Gumbel integral.
- **Neighbours.** `attention` owns the entropy-regularised view, `temperature` the scale, and `infonce` candidate sampling.

### clip

- **Essence.** CLIP scores each image and caption by a scaled dot product of two separately computed unit vectors. On a finite product space with full support and independent marginal negatives, attaining the unrestricted symmetric population optimum requires the pointwise mutual information matrix to have rank at most $d+1$.
- **Question.** How can images and sentences share one classifier, without a fixed list of classes?
- **Main result.** The score matrix has rank at most $d$ and differs at the unrestricted symmetric population optimum from pointwise mutual information by one global constant. This necessary rank condition specifies no approximation norm. In the noisy-caption example with $N$ concepts, the optimum needs $d$ of at least $N-1$, and a regular simplex attains it.
- **Sections.**
  1. Introduction and history: DeViSE, caption prediction, ConVIRT, and why the authors gave up generating captions.
  2. Two encoders and one score matrix.
  3. The symmetric contrastive loss and its gradient.
  4. The population optimum and its rank condition.
  5. Hard targets in the two retrieval directions. Use the off-diagonal cell $(3,1)$ to ask what probabilities a second pair of towers could supply.
  6. Zero-shot classification as maximum likelihood with a uniform prior.
  7. Evidence: transfer, scaling laws and compute.
  8. Robustness to distribution shift, and the controlled test that credits the data.
  9. Failures: word order and binding, rare concepts, written words, the modality gap.
  10. Variants: ALIGN, LiT, NegCLIP and SigLIP.
  11. Limits and open questions.
- **Appendix.** The first-order linear-tower expansion and its Eckart-Young step (product penalty, no feature normalisation), the simplex construction, sharded computation of the loss, and the bias probes.
- **Neighbours.** `infonce` owns the unrestricted optimum and the information bound, `zero-shot` the prompts, `noise` false negatives, and `siglip` the sigmoid loss.

Page numbers in the entries below are PDF pages as printed by `tools/sources.py page`. "Ours" marks a step or number computed for the plan, and "not opened" a source named from memory.

### cross-entropy

**Essence.** The log loss charges a forecast q the amount -log q(x) when x occurs. Its mean under p equals H(p) + KL(p||q), so minimising it over a model family finds the member closest to p in KL when a minimiser exists, and no choice of q can go below H(p).

**Question.** The student can fit a line by squared error, but cannot say what loss a predicted distribution deserves, or what a fitted model estimates when the family is wrong.

**Main result.** For p, q on a countable set with H(p) finite, E_p[-log q(X)] = H(p) + KL(p||q) >= H(p), with equality iff q = p. It is infinite if q(x) = 0 where p(x) > 0. Proof: add and subtract log p, then use log u <= u - 1. Corollary for discrete outcomes: with p the empirical distribution, maximum likelihood is KL projection onto the family. For densities, state it through the expected loss.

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

**Packed.** `.sources/packs/cross-entropy.md` settles the open points.
- With three or more outcomes and positive forecasts, a finite local score is proper exactly when it is a_x - lambda log q(x) with lambda >= 0, and strictly proper when lambda > 0. The pack's proof assumes no smoothness, and the coordinator checked it. For countably many outcomes p and q differ in two places only, so the same proof applies when the expected losses are finite.
- Cite Table 1 of `deletang23`, whose abstract gives different numbers.
- "22 of 28" in `hui-belkin` means better or equal, with the loss rescaled at 42 or more classes.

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
8. *Momentum.* Conditioning is a separate cost from noise. On noiseless quadratics kappa becomes sqrt(kappa), but momentum raises the noise floor about as a step of eta/(1 - beta) would.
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

**Packed.** `.sources/packs/sgd.md` settles the open points, and `.sources/packs/sgd-check.py` reproduces its numbers.
- The main bound matches `bcn18` Theorem 4.6, whose mu is an angle constant and whose c is our mu.
- Bounded variance fails for least squares, so the more general assumption goes beside the theorem, with a smaller step cap.
- On the quadratic the exact floor is 1/(2 - eta) of the bound: half for small steps, equal at eta = 1/L.
- No batch-size scaling rule holds in general (`shallue19`), and 1/k steps need a constant above 1/mu.

### backprop

**Essence.** The derivative of a scalar output with respect to an intermediate value is the sum, over the operations that use it, of their own derivatives times a local slope. Visiting the graph once in reverse therefore yields every partial derivative, at a small multiple of the cost of one evaluation, provided the forward values are still available.

**Question.** The student can apply the chain rule to a chain of layers, but not to shared values, and cannot bound the cost or say what must be stored.

**Main result.** Let a program compute v_1,...,v_m in topological order from differentiable elementary operations, with scalar output v_m. Set vbar_m = 1 and vbar_i = sum over consumers j of vbar_j dv_j/dv_i. Then vbar_i = dv_m/dv_i for all i, and if every operation has a backward rule costing at most omega - 1 times the operation, value and gradient together cost at most omega times the forward pass. For arithmetic, omega is 3 counting multiplications and divisions, and 5 counting all operations. Proof: reverse induction, perturbing v_i and holding other earlier values fixed. The sum over paths gives a second view.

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

**Appendix.** Convolution VJPs, logarithmic checkpointing, NP-hardness of optimal accumulation, implicit differentiation.

**Neighbours.** `gradients` counts cost for a chain of layers and owns finite differences and kinks. This chapter proves the graph version. `initialisation` owns the size of the products. Covers `chain` and `checkpointing`. The table also gives `chain` to `gradients`: assign it here.

**Sources.**
- Murphy, 13.3 pp. 468-476: both modes, VJPs, graphs.
- Bishop, 5.3 pp. 261-268, efficiency p. 266: classical derivation and O(W) count.
- `rhw86`: original popular paper.
- `griewank-who`, pp. 1-3 history, pp. 8-9 cost and memory: theory and credit.
- `baydin-ad`: survey of systems.
- `chen-sublinear`, pp. 4-6, 8: checkpointing.

**Packed.** `.sources/packs/backprop.md` settles the open points. Linnainmaa's reverse sweep (1976) served rounding-error analysis, Werbos's thesis (1974) served statistical models, and his application to networks dates from 1981. The normalisation VJP in the pack's appendix goes to `batchnorm`.

### initialisation

**Essence.** At initialisation, the weight scale sets how activation and Jacobian second moments change through successive layers. Critical scaling keeps the mean squared Jacobian singular value near one, while dynamical isometry requires the singular values themselves to concentrate near one.

**Question.** The student can compute every gradient, but cannot predict why a 30-layer network receives none of useful size before its first update.

**Main result.** For layers h^l = W^l phi(h^(l-1)) + b^l with independent Gaussian weights of variance sigma_w^2/n and biases of variance sigma_b^2, as width grows the mean squared preactivation obeys q^l = sigma_w^2 E[phi(sqrt(q^(l-1)) z)^2] + sigma_b^2, with z standard normal. Squared gradients scale per layer by chi = sigma_w^2 E[phi'(sqrt(q) z)^2]. At a fixed point, chi = 1 preserves the mean squared Jacobian singular value in the mean-field calculation. This condition alone gives no control over the spread of singular values. For ReLU without bias both factors are sigma_w^2/2, giving variance 2/n. Proof: condition on the previous layer, whose outputs make h^l Gaussian, then apply the law of large numbers.

**Sections.**
1. *Introduction and history.* Hochreiter, Bengio, pretraining, Glorot and Bengio, He.
2. *Symmetry and random weights.* Zero or equal weights keep units identical, so weights must be random. The scale remains.
3. *Variance propagation in linear layers.* Fan-in, fan-out and Glorot's compromise.
4. *Activation functions.* Nonlinearity changes the factor: saturation for sigmoid and tanh, one half for ReLU.
5. *The mean-field recursion and criticality.* Main result, and correlation between two inputs.
6. *Finite width.* The mean can be right while single networks fluctuate, with log variance near 5L/n for ReLU.
7. *Residual connections.* For a conditionally zero-mean residual branch that preserves second moments, the factor becomes 1 + alpha^2. Scaling alpha^2 as 1/L keeps the product bounded.
8. *Normalisation.* Compare activation scaling with gradient propagation. In the wide, large-batch limit of a plain batch-normalised ReLU network, the predicted squared-gradient growth factor is about 1.467 per layer.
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
- For symmetric ReLU weights, the pack derives the tangent second moment at finite width using sign symmetry. Its backward-norm calculation uses an independent isotropic output vector. For general activations, use Yang's infinite-width result with its independently sampled, zero-mean output layer condition.
- Attribute the log-variance term 5L/n for equal-width Gaussian ReLU networks to Hanin and Nica, Theorem 1. Keep the simulations as checks.
- `resnet` p. 5 argues plain networks did not suffer vanishing gradients, so do not credit residuals to that alone.
- He et al. (pp. 5-6) show Glorot scaling converging at 22 layers and stalling at 30. Report both.

### generalisation

**Essence.** Training error is a biased estimate of future error because the same sample chose the model. The size of the bias is bounded by how many models the sample could have chosen among, or by how much the choice depends on any one example.

**Question.** The student can minimise a training loss, but cannot say how far the result can be trusted on new data, or how much a reused test set still proves.

**Main result.** Let a loss lie in [0,1] and let H be a finite set of k predictors fixed independently of n i.i.d. examples. With probability at least 1 - delta, every h in H satisfies |R(h) - Rhat(h)| <= sqrt(log(2k/delta)/(2n)). Proof: Hoeffding for one h, then a union bound. One statement covers a test set (k = 1), a validation search (k configurations) and a finite class. At n = 10,000 and delta = 0.05 the bound is 0.014 for k = 1 and 0.023 for k = 1,000 (ours).

**Sections.**
1. *Introduction and history.* Model, loss and optimiser as empirical risk minimisation. Vapnik and Chervonenkis, Valiant.
2. *Error of a fixed predictor.* Held-out data, Hoeffding, confidence intervals.
3. *Selection and uniform convergence.* The choice breaks independence. Main result, validation, cross-validation.
4. *Infinite classes.* k is infinite, so count behaviours on the sample: Rademacher complexity by symmetrisation, VC dimension as a corollary.
5. *Stability and regularisation.* A second route that inspects the algorithm: the expected gap equals average replace-one sensitivity, and an L2 penalty bounds it when the loss is convex and Lipschitz or smooth.
6. *Bias and variance.* Bounds are worst case. Averaging over training sets splits squared error exactly.
7. *Interpolation and double descent.* Zero training error with good test error contradicts the usual reading of 4 and 6, not the theorems.
8. *Evidence.* Random labels, and new test sets for CIFAR-10 and ImageNet.
9. *Limits.* Dependence, distribution shift, adaptive reuse, vacuous bounds.

**Appendix.** McDiarmid and the full Rademacher proof, Sauer's lemma, no free lunch, PAC-Bayes, adaptive data analysis.

**Neighbours.** `linear` derives the minimum-norm solution and states the peak at d = B without proof: link to both. `ridge` owns shrinkage. `svm` owns margins and the leave-one-out bound. `kernels` and `ntk` own their function spaces. Covers `recipe` (section 1), `bias-variance-tradeoff`, `double-descent` and the theory of `regularisation`. Dropout, early stopping and augmentation stay in the satellite.

**Sources.**
- Shalev-Shwartz and Ben-David, Corollary 4.6 p. 57, Theorems 11.1-11.2 pp. 146-147, 13.2 p. 174, Corollary 13.6 p. 177, Theorem 26.5 p. 378: the theory.
- Murphy, 5.4 pp. 223-228: compact version.
- Bishop, 3.2 pp. 167-171, and ISLP `islp_website`, 2.2.2 p. 41, 10.8 pp. 439-440: bias-variance, double descent.
- `zhang17`, pp. 1-4: random labels.
- `nagarajan19`, Theorem 3.1 p. 7: uniform convergence can fail.
- `recht19`, pp. 1-4: replication and three-way split of the drop.
- `belkin-dd`, pp. 3-7: double descent.
- Vapnik and Chervonenkis (1971), not opened: original.

**Packed.** `.sources/packs/generalisation.md` settles the open points. Its second central statement goes beside the main result: when each model is chosen after seeing earlier scores, k is the number of models that could have been submitted over all score histories. With 1,000 one-bit replies at n = 10,000 the bound is 0.187 instead of 0.023. The pack recomputes the numbers marked as ours, and the finisher checks them again.

### adam

**Essence.** Adam divides an average of recent gradients by their recent root mean square, coordinate by coordinate. The gradient's units cancel, so the learning rate alpha sets how far a weight moves, and the ratio of average gradient to root mean square sets how much of that distance is used.

**Question.** The student can choose one step size for all weights, but cannot handle gradient scales that differ by orders of magnitude, or say what normalising them loses.

**Main result.** Let m_t and v_t be exponential averages of g and g^2 from zero, with beta1^2 < beta2, eps = 0 and v_t > 0. Multiplying a coordinate's whole gradient sequence by c > 0 leaves its updates unchanged. Each update is at most alpha (1 - beta1)/sqrt((1 - beta2)(1 - beta1^2/beta2)), which is 7.27 alpha at the defaults. A constant gradient gives exactly alpha, and zero-mean independent noise about 0.23 alpha in root mean square (ours). Proof: homogeneity, then Cauchy-Schwarz on the two weighted sums.

**Sections.**
1. *Introduction and history.* AdaGrad for sparse features, RMSProp in lecture notes, Adam.
2. *Diagonal preconditioning.* One step size fails on unequal scales. AdaGrad's sum repairs this, but its rates only shrink.
3. *Moment estimates and bias correction.* Forgetting keeps steps alive. Starting from zero biases both averages by 1 - beta^t.
4. *Scale invariance and the step bound.* Main result.
5. *Signal, noise and curvature.* Noise shortens steps. v is a second moment, not a Hessian.
6. *Failure of convergence.* The ratio is not an unbiased gradient. With beta2 = 0 it is the sign: a gradient of C with probability 1/3 and -1 otherwise has positive mean for C > 2, yet the average step goes uphill. AMSGrad, and convergence for large beta2.
7. *Decoupled weight decay.* An L2 term is normalised too, so weights with large gradients decay less. AdamW decays outside the ratio.
8. *Warmup.* At t = 1 every coordinate moves by alpha on the evidence of one batch. Rival accounts: post-norm gradients, large batches.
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

**Packed.** `.sources/packs/adam.md` settles the open points, and `adam-check.py` beside it reproduces the numbers.
- The paper writes 3.16 alpha as a bound at the defaults. Two equal gradients after a long silence already give 4.25 alpha. 7.27 alpha holds at every step and cannot be improved.
- PyTorch's `AdamW` multiplies the decay by the learning rate, and the AdamW paper does not.
- Reddi et al. choose the problem after the betas. Zhang et al. fix the problem first. Keep that order of quantifiers.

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
- `batchnorm`, p. 2 (drifting bias), pp. 3-4 (algorithms), p. 5 (scale), p. 7 (2.3 times fewer steps for batch normalisation alone and about 14 times fewer for the modified recipe): original.
- `layernorm`, eq. 3 p. 2, table 1 and eq. 6 p. 4: original and invariances.
- `arora-bn`, Lemma 2.2 p. 4, results pp. 2-3: theory for the main result.
- `laarhoven17`, pp. 3-5, and `smd`, Theorem 1 p. 5: decay and equilibrium.
- `santurkar18`, figs. 1-4 pp. 2-5, Theorems 4.1-4.4 p. 8: test and rival theory.
- `nfnet`, pp. 1-4, and `zhu-nonorm`, pp. 1-5: replacements.

**Open points.**
- Invariance holds per neuron for batch norm, but only for the whole matrix for layer norm on its output. Pre-norm does not give scale invariance for a single weight matrix. The pack derives a joint symmetry when scaling all residual-stream writers at zero epsilon with an untied output head. Keep the per-matrix results separate from this joint symmetry.
- The equilibrium assumes plain SGD and constant G. Our simulation gave ||w||^2 = 7.03 against 7.07. Momentum and Adam change it.
- Santurkar's Theorem 4.1 has a factor gamma^2/sigma^2 and concerns one layer's activations. Smoothness follows only if that factor is not large.
- The noise experiment refutes stable moments as the cause, not every notion of covariate shift.

### mle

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

### embeddings

**Essence.** A token id is a name, so a network must begin with one free vector per name. When a score is an inner product of two such vectors, training fits a rank-$d$ factorisation of a table of log co-occurrence statistics, and tokens used in similar contexts receive similar vectors.

**Question.** How does a string become vectors, and why should those vectors come to mean anything?

**Main result.** Score "token $v$ follows $u$" by $e_u^\top w_v$ and train softmax cross-entropy. If $d$ does not restrict the score matrix, the optimum is $\log p(v\mid u)+c_u$. With $k$ negative samples from the unigram distribution, it is $\mathrm{PMI}(u,v)-\log k$ (Levy and Goldberg). Proof: treat each score as free and set its derivative to zero, giving $x=\log(a/b)$ for $a\log\sigma(x)+b\log\sigma(-x)$. With smaller $d$ the result is a weighted low-rank fit. Unseen pairs send the optimum to $-\infty$.

**Sections.**
1. Introduction and history: Bengio et al. (2003), word2vec (2013), subwords (2016).
2. Segmentation and the vocabulary: characters, words and subwords trade sequence length against vocabulary size and rare units.
3. Byte pair encoding: the merge algorithm, worked by hand, fixes the ids.
4. The embedding matrix: ids carry no order, so use one-hot vectors. Lookup is a matrix product, and the gradient reaches only the rows present.
5. Embeddings as factorised co-occurrence: the main result, then a small SVD example.
6. Geometry and analogies: what the factorisation predicts about neighbours.
7. The output matrix and weight tying: the same argument at the other end. In a model with no layers, tying forces symmetric scores, which bigrams violate.
8. Continuous inputs: a patch needs a projection and no table.
9. Evidence, then limits: one vector per type, frequency effects, tokeniser failures.

**Appendix.** Unigram segmentation, hierarchical softmax, GloVe and RAND-WALK.

**Neighbours.** Covers `tokens`, `tokenisers`, `bpe`, `word2vec`. `softmax` owns the output rank bottleneck and sampled softmax. `infonce` owns the density-ratio proof for a list of candidates. `vit` owns patch size. `tokenisers` keeps normalisation, byte fallback and unigram models.

**Sources.**
- Murphy (`pml-book`), PDF pp. 735-742, sec. 20.5: LSA, PMI, word2vec, GloVe, RAND-WALK. Also p. 56, sec. 1.5.4.4, for BPE. Bishop 2006 has no treatment.
- `bengio03` pp. 3-6: learned table and motivation. `mikolov13` pp. 2-4, sec. 2: skip-gram and negative sampling.
- `levygoldberg14` pp. 3-5, secs. 3.1-3.3: theorem. Pp. 7-8, sec. 5: tests, where SGNS still wins on analogies.
- `bpe` p. 3, sec. 3.2: algorithm. `unigram` pp. 3-4: comparison.
- `presswolf` pp. 2-5: tying and its evidence.

**Open points.**
- The no-layer softmax result is our bridge from word2vec to language models. Find a published source, probably Elhage et al. (2021), or mark it as ours.
- word2vec samples negatives from the unigram distribution to the power 3/4, which changes the shift. Levy and Goldberg's main formula uses the plain unigram.
- The usual analogy test excludes the query words, which flatters the result. Find the critique.
- Credit BPE compression to Gage (1994), and its use for words to Sennrich et al.
- Do not say a deep transformer's table factorises PMI. The theorem covers the shallow model.

### positions

**Essence.** Self-attention without a mask commutes with permutations of its tokens, so order must be supplied. If a bilinear score may depend on position only through the offset, position must act on queries and keys through powers of one matrix. Requiring lengths to be preserved makes that matrix a rotation, which is RoPE.

**Question.** What can attention not distinguish, and which ways of adding position give scores that depend on relative distance?

**Main result.** Let $P_m$ act on queries and $S_n$ on keys, with $P_0=S_0=I$, and require $P_m^\top S_n=G(n-m)$ for all integers. Setting $m=0$ and then $n=0$ gives $S_n=G(n)$ and $P_m^\top=G(-m)$. So $G(a+b)=G(a)G(b)$ and $G(n)=A^n$. If the maps preserve length, $A$ is orthogonal and splits into plane rotations and signs $\pm1$. The change of basis is absorbed by $W_Q$ and $W_K$, leaving only the frequencies to choose. Without length preservation, $A$ may also decay or grow, as in xPos.

**Sections.**
1. Introduction and history: recurrence and convolution had order built in.
2. Permutation equivariance: proof for attention and for the per-token MLP, hence for the stack.
3. What a causal mask reveals: one layer still ignores the order of earlier tokens, but prefix size leaks when the tokens differ. This limits the claim that position is always needed.
4. Absolute encodings: the learned table and sinusoids. The sinusoidal product $\sum_i\cos\omega_i(m-n)$ is a stationary kernel.
5. Cross terms: adding content destroys that property inside the score, and general $W_Q$ and $W_K$ destroy it even for the position terms alone.
6. Relative scores: an additive bias $b(n-m)$ (Shaw, T5, ALiBi), the simplest repair.
7. Rotary encoding: the main result, then the block form and its cost.
8. Choosing the frequencies: resolution, period and aliasing.
9. Length generalisation: extrapolation, interpolation, and evidence that disagrees.
10. Limits and open questions.

**Appendix.** NTK-aware scaling and YaRN, two-dimensional RoPE, pairing conventions in code.

**Neighbours.** Covers the core of `rope`, which needs no survey of its own. Its page keeps frequency scaling, two-dimensional forms and implementation. `kernel-approximation` owns Bochner's theorem. `long-context` owns usable context. `vit` owns grid interpolation. `kv-cache` uses the fact that rotated keys can be stored.

**Sources.**
- Murphy, PDF pp. 558-559, sec. 15.5.3: sinusoids. Nothing on RoPE, and no second textbook.
- `attention` p. 6, sec. 3.5: sinusoids and the learned tie. `shaw` pp. 2-5: relative terms.
- `rope` pp. 4-6, secs. 3.2 and 3.4.1: original derivation. P. 8, sec. 3.4.3: decay claim.
- `yun-universal` p. 4, theorems 2 and 3: what position adds to expressivity.
- `alibi` pp. 3-6: extrapolation. `haviv` pp. 3-5: no encoding. `kazemnejad` pp. 4-6: contrary evidence and theorem 1. `interpolation` pp. 4-5 and `yarn` pp. 4-6: extension.

**Packed.** `.sources/packs/positions.md` settles the open points, and `positions-check.py` beside it reproduces the numbers.
- The group argument is published (STRING 2025, theorems 3.2 and 3.4, with related forms elsewhere). Credit it. The version with separate query and key maps was not found in a limited search.
- For fixed content a rotation score cannot decay, since it returns arbitrarily close to earlier values. RoFormer bounds a factor of the score.
- ALiBi extrapolates in perplexity and mostly fails the tasks.
- `checks/positions.py` and `checks/rope.py` depend on code and figures of the current pages.

### block

**Essence.** A transformer block alternates two kinds of update to a table of tokens by features. Attention mixes rows with weights computed from the data, the MLP changes each row by one shared nonlinear function, and both add their result to a running sum.

**Question.** Why these parts, in this arrangement, and what fails when one is removed?

**Main result.** With its attention weights held fixed, a head maps $X$ to $A_mXW_V^mW_O^m$, a Kronecker product of a token map and a feature map. A layer of $h$ heads is therefore a linear map of Kronecker rank at most $h$, and the MLP acts as the same function on every row. Proof: split $W_O$ into strips and vectorise. This fixes the role of each part. One head uses the same weights for every feature, several heads relax this, and the nonlinearity lies in the MLP, the norms and the computation of the weights. Yun et al. (theorem 2) show the combination is enough: such stacks, without normalisation, approximate any continuous permutation-equivariant map on a compact set in $L^p$, $p<\infty$.

**Sections.**
1. Introduction and history: the 2017 encoder layer, then what changed.
2. Token mixing and feature mixing: the two axes and notation.
3. Multi-head attention as a sum of Kronecker products: main result, parameter and operation counts.
4. The position-wise MLP: why averages of values are not enough, with an example. Width and gating.
5. Residual updates: unrolling gives a sum of all updates. The collapse theorem in `attention` no longer applies, though nothing proves that rows stay distinct.
6. Placement of normalisation: pre-LN keeps an identity path, post-LN rescales it. Xiong et al. give the gradient orders.
7. Expressive power: Yun's theorem and the roles in its proof.
8. Parameters, operations and activation memory: $12d^2$ per standard block.
9. Variants: RMSNorm, SwiGLU with the $2/3$ width rule, parallel sublayers.
10. Evidence: ablations, head pruning, norm placement. Limits.

**Appendix.** Sketch of Yun's construction, MLPs as key-value memories.

**Neighbours.** Covers `heads`, `transformer-mlp`, `rmsnorm`, `swiglu`. Move the core of `masks` to `gpt`, with a paragraph on padding here. `heads` needs no survey: `attention` has the rank limit and head-count experiment, this chapter has the algebra, `vit` the convolution theorem and `structured` the pruning. Its page keeps the reshape and what trained heads do, including induction heads. `initialisation` owns residual gradients and layer norm.

**Sources.**
- Murphy, PDF pp. 557-561, secs. 15.5.2-15.5.5: block and comparison with CNNs and RNNs. P. 481, sec. 13.4.4: residuals.
- `attention` pp. 3-5 and 9: original and ablations.
- `yun-universal` pp. 4-8: theorem and proof. `dong-rank` p. 6: what skips prevent.
- `prenorm` p. 5, theorem 1. `glu` pp. 2-3. `rmsnorm` pp. 3-4. `ffnmemory` pp. 2-6.
- `prunedheads` pp. 3-7: heads after training.

**Packed.** `.sources/packs/block.md` settles the open points.
- The Kronecker form is credited to Elhage et al. (2021). The rank is exactly h when the token maps and the feature maps are each linearly independent.
- Section 4 proves that attention with residuals is linear on identical tokens, so it cannot compute XOR there. Keep the condition, since one different token removes the limit.
- Yun's construction has no normalisation, unbounded weights and exponential depth.
- Xiong's theorem gives upper bounds at initialisation. Some translation studies prefer post-LN at 6 layers or fewer.
- `attention.mdx` says that skip connections stop the collapse (claim 3.1). The claim only shows that some weights avoid it. Correct that sentence.

### gpt

**Essence.** Any distribution over sequences factorises into next-token conditionals. A causal mask lets one network compute all $N$ of them in one pass, so maximum likelihood on raw text becomes ordinary classification with $N$ labels per sequence.

**Question.** How can a transformer define a probability for a whole text, learn it without labels and then produce text?

**Main result.** If output $t$ depends only on $x_{\le t}$, the softmax outputs $p_\theta(x_{t+1}\mid x_{\le t})$ multiply to a normalised distribution over sequences of fixed length, for every $\theta$, once the first token is fixed. Normalisation follows by summing from the last token backwards. One pass on shifted input gives the exact log-likelihood, and its expected negative is $H(p)+\mathrm{KL}(p\Vert p_\theta)$. For the population loss and a large enough model, the minimum is the true conditional on every prefix that can occur. Causality follows by induction over layers, since masked attention, per-token MLPs and per-token norms each preserve it. Sampling token by token then draws exactly from $p_\theta$.

**Sections.**
1. Introduction and history: Shannon, n-grams, neural and recurrent models, GPT-1 to GPT-3.
2. The chain rule and maximum likelihood: the objective, before any architecture.
3. Causal masking: the leak without it, the triangle, the main result.
4. Training on shifted sequences: loss, teacher forcing, perplexity, a worked example.
5. The GPT architecture: embeddings, blocks, output matrix, parameter count.
6. Masked language modelling: BERT gives up the factorisation for two-sided context. What each can compute.
7. Generation as ancestral sampling: exact, but errors feed back.
8. The most probable sequence: why the mode is a different goal. The empty-translation result is the evidence. Link to `decoding`.
9. Prompting and in-context learning: tasks as conditionals, with GPT-2 and GPT-3 evidence.
10. Limits: contamination, likelihood against usefulness, order of factorisation.

**Appendix.** Termination and distributions over all finite strings, BERT's 80/10/10 corruption, dataset details.

**Neighbours.** Covers `bert` and should take the core of `masks`. Make `decoding` its own survey, covering `decoder-sampling`: its subject is choosing from a known distribution (beam search, temperature, truncation, minimum Bayes risk), a separate argument with its own literature. If that is rejected, sections 7 and 8 grow. `cross-entropy` owns the KL identity, `chinchilla` scaling, `kv-cache` fast generation.

**Sources.**
- Murphy, PDF p. 539, sec. 15.2.4: teacher forcing. Pp. 567-574, sec. 15.7: BERT and causal models. P. 131, sec. 3.6.1.2: Markov models. Bishop, sec. 13.1: Markov models only.
- `bengio03`: neural language model. `gpt1` p. 3, sec. 3.1. `gpt2` pp. 2-5 and 8-9 (overlap). `gpt3` few-shot sections.
- `bert` pp. 4 and 12: objective and corruption.
- `catemptytongue` p. 3, table 1: exact search returns the empty translation for 51.8% of sentences. `nucleus` pp. 5-7, sec. 4.3.

**Packed.** `.sources/packs/gpt.md` settles the open points.
- The product is a distribution over finite strings exactly when the model stops with probability one (Du et al. 2023). A softmax model with a finite window always does.
- Section 3 uses the pack's two-token model. Its eight text probabilities sum to 1, and to 1.269 when the mask is removed.
- Cho withdrew the claim that BERT is a Markov random field. BERT's conditionals need not come from one joint distribution.
- The measured cost of exposure bias was small in one careful study, and its usual remedy, scheduled sampling, is inconsistent.
- The old `bert` page overstates why some chosen tokens stay unchanged. The measured effect is small.

### vit

**Essence.** Cut an image into patches, treat them as tokens, and an ordinary transformer encoder becomes an image classifier. It assumes far less about images than a convolution, and data, augmentation or a teacher must supply what the assumption did.

**Question.** What does a convolutional network know about images in advance, and what does it cost to learn that instead?

**Main result.** Cordonnier et al., theorem 1: multi-head self-attention with $K^2$ heads and suitable relative position encodings of dimension at least 3 can approximate any $K\times K$ convolution to any accuracy, for up to $\min(d_h,d_{\text{out}})$ output channels. Proof idea: each head concentrates on one offset through a quadratic position score, and its value and output matrices hold the kernel weights for that offset. So, in that setting, attention contains convolution. The difference lies in what training prefers from finite data, which suggests, without proving it, a gap that shrinks as data grows.

**Sections.**
1. Introduction and history: attention inside CNNs, attention on pixels, then ViT.
2. Locality and weight sharing: what convolution fixes, and translation equivariance.
3. Patches as tokens: $N=HW/P^2$. Halving $P$ gives 4 times the tokens and 16 times the attention scores, though total arithmetic for ViT-B grows about 4.5 times from $P=16$ to $P=8$.
4. The Vision Transformer: shapes, class token or mean pooling, parameter count.
5. Attention can express convolution: the main result.
6. Inductive bias and sample size: the prediction, then ViT's data experiment.
7. Replacing data by augmentation and regularisation: DeiT and Steiner et al. weaken the claim that ViT needs hundreds of millions of images.
8. Position and resolution: learned two-dimensional structure and interpolation.
9. Hierarchical and hybrid variants: Swin, convolutional stems, ConvNeXt.
10. Evidence at equal compute: ConvNets match ViTs in one large study. Limits.

**Appendix.** Proof details, resizing arithmetic, attention maps, class token ablation.

**Neighbours.** Covers DeiT's training recipe. The page `deit` keeps the distillation token, since it depends on Part 5. `block` owns the encoder, `positions` the encodings, `embeddings` the patch projection as an input map. `convolution` owns the operation. `clip` and `dino` own other training signals.

**Sources.**
- Murphy, PDF pp. 561-563, secs. 15.5.5-15.5.6: comparison and ViT. Chapter 14 for CNNs. Bishop, sec. 5.5.6: weight sharing.
- `vit` pp. 3-4, sec. 3.1: model and bias. Pp. 6-8, secs. 4.3-4.5: data, compute, inspection. Pp. 17-18: pooling and position ablations.
- `cordonnier-conv` pp. 3-5, theorem 1 and proof; p. 7, table 1: CIFAR-10.
- `deit` pp. 9 and 15: results and ablations. `howtotrainvit` pp. 5-7.
- `convnext`; `convnets-scale` pp. 1-3: the challenge.

**Packed.** `.sources/packs/vit.md` settles the open points, and `vit-check.py` beside it reproduces the numbers.
- With $K^2$ heads the theorem holds only in the limit. Finite position-only scores give every pixel some weight, so $K^2$ heads cannot realise every kernel exactly, and $K^2+1$ heads can. This is our argument, checked by the coordinator.
- No published patch version was confirmed. Li et al. (2021) prove one for heads as wide as the token, and a search result says the paper was withdrawn from ICLR 2022. Present it with that caution or leave it out.
- The same fixed permutation of patches in training and test leaves ViT's distribution of predictions unchanged. It shows how little ViT assumes about images.

### kv-cache

**Essence.** In a causal model, new tokens never change the internal states of old ones, so past keys and values can be stored and reused exactly. This turns generation from an arithmetic problem into a memory problem, and the size of the cache per sequence then governs both batch size and speed.

**Question.** Why is generating a token slow on hardware that processes a prompt quickly, and which changes to attention help?

**Main result.**
- *Exact reuse.* If every operation at position $t$ depends only on positions $\le t$, and weights and position assignments are fixed, appending a token leaves all earlier keys and values unchanged. Induction over layers. Total attention scores for $T$ tokens fall from order $T^3$ to order $T^2$.
- *Bandwidth ceiling.* Let a decode step read $W$ bytes of weights and $C$ bytes of cache for each of $b$ sequences, at bandwidth $\beta$. Then throughput is at most $b\beta/(W+bC)<\beta/C$. Batching shares the weights but never the cache. Memory $M$ also requires $b\le(M-W)/C$. So once batches are large, only a smaller $C$ helps.

**Sections.**
1. Introduction and history: incremental decoding, Shazeer (2019).
2. Causal invariance and exact reuse: first result.
3. Cache size: $2Lh_{kv}d_h$ numbers per token, worked for a 7B model.
4. Prefill and decode: the same network with different ratios of arithmetic to memory traffic.
5. The bandwidth ceiling: second result, which sets the target for the rest.
6. Sharing keys and values: MQA, then GQA as the interpolation.
7. Low-rank caches: MLA, why absorbing the up-projections avoids rebuilding keys, and why RoPE needs a separate path.
8. Bounding the length: rolling windows and attention sinks.
9. Comparison table: bytes per token, quality, conversion cost.
10. Limits: quantised caches, eviction, quality evidence. Fixed-size state links to `linear-attention`.

**Appendix.** Shazeer's operation counts, checkpoint conversion, MLA in full.

**Neighbours.** Covers `mqa`, `gqa`, `mla`, `prefill-decode` and only the rolling cache of `sliding-window`. `linear-attention` owns how far windows reach. `roofline` owns the performance model. `paged-attention`, `continuous-batching` and `speculative-decoding` own serving. `gpt` proves causality, which is restated here.

**Sources.**
- Hennessy and Patterson, PDF pp. 339-342, sec. 4.3: roofline. No book covers the cache, and Murphy omits it.
- `mqa` pp. 3-6, secs. 2.3-3.1: memory-to-arithmetic ratios $n/d$ and $n/(dh)$. P. 8, table 1: BLEU 26.7 to 26.5.
- `gqa` pp. 1-4. `deepseekv2` pp. 7-9, sec. 2.1. `mistral` pp. 2-3.
- `palminference` pp. 2-3, sec. 2: measured trade-offs and a 3 TB cache example.
- `attn-sinks` pp. 2-6: a plain window fails, sinks repair it.

**Open points.**
- The throughput formula is simple and probably published, perhaps in the JAX scaling book. Find it. It ignores overlap, on-chip caches and communication, and is an upper bound.
- "Exact" means exact in real arithmetic. Batched kernels can change the last bits.
- Bidirectional attention, batch statistics and re-indexed positions all break reuse.
- MLA's table uses $d_c=4d_h$. Its quality comparison is by its authors.
- The graph puts MQA, GQA and MLA in Part 3 but this chapter in Part 7. Move it forward, or make those pages link ahead.

### linear-attention

**Essence.** Softmax attention must keep every past key, because its similarity has no finite exact factorisation. Replace the similarity by $\phi(q)^\top\phi(k)$ and the past collapses into a matrix of fixed size, updated once per token. The layer becomes a recurrent network, with both its speed and its limited memory.

**Question.** Can attention avoid the $N^2$ comparisons, and what must it give up?

**Main result.** With $S_t=S_{t-1}+\phi(k_t)v_t^\top$ and $z_t=z_{t-1}+\phi(k_t)$, causal kernel attention is $y_t^\top=\phi(q_t)^\top S_t/\phi(q_t)^\top z_t$, provided the denominator is positive. Cost is $O(N)$ in length with constant state. The price: a model whose state takes $|\mathcal S|$ values copies a uniform string of length $L$ over $D$ symbols with probability at most $|\mathcal S|/D^L$, since each state yields one output (Jelassi et al., theorem 2.7). The exponential kernel escapes because its Gram matrix on $N$ distinct points has rank $N$.

**Sections.**
1. Introduction and history: fast weights (1990s), sparse patterns (2019), linear attention (2018-2020), state space models.
2. Restricting the pairs: the natural first proposal. Windows reach $L(w-1)$ tokens back after $L$ layers. Strides and global tokens shorten paths.
3. Exchanging the order of summation: what associativity needs, and why softmax blocks it.
4. Linear attention as a recurrence: first half of the main result.
5. Choosing the feature map: ELU+1, and Performer's positive random features with their variance.
6. The capacity of a fixed state: second half, plus interference between keys.
7. Forgetting: a decay $S_t=\gamma S_{t-1}+\cdots$, then data-dependent decay.
8. State space models: the same recurrence reached from linear systems. Selection, and the duality of Mamba-2.
9. Hybrids: a few exact layers restore recall.
10. Evidence, table and limits, including the hardness of approximating softmax.

**Appendix.** HiPPO, S4 kernels and discretisation, the Performer variance proof, BigBird's theorems.

**Neighbours.** Covers `state-space-models`, `hybrids`, `sparse-attention` and the reach of `sliding-window`. `state-space-models` deserves a longer satellite for discretisation, S4 and parallel scans, though not a survey. `kernel-approximation` owns random features. `flashattention` keeps softmax exact. `attention` already shows the reordering, so start from the recurrence.

**Sources.**
- Murphy, PDF pp. 563-567, sec. 15.6: taxonomy. Bishop, sec. 13.3: linear dynamical systems.
- `linear-kath` pp. 3-5, secs. 3.2-3.4. `shen-efficient` pp. 3-5: earlier factorisation. `schlag` pp. 2-6: fast weights and capacity.
- `performer` pp. 3-6, lemmas 1-2. `alman-song` p. 3, theorems 1.3-1.4.
- `jelassi` p. 4, theorem 2.7. `zoology` pp. 4-8: recall in practice.
- `mamba` pp. 5-7; `mamba2` pp. 13-18 (recheck: its page numbers were shifted when this was written); `s4` pp. 3-6.
- `sparse` pp. 3-5, `longformer` pp. 3-4, `bigbird` pp. 5-6. `lra`: an early benchmark.

**Open points.**
- Credit is shared: Schmidhuber (1992) for the update, Shen et al. for the reordering, Katharopoulos et al. for the causal RNN form.
- Theorem 2.7 bounds states, so real-valued state needs a precision assumption.
- The hardness result assumes SETH, $d$ of order $\log n$ and entries of order $\sqrt{\log n}$. It is not unconditional.
- Mamba-2's duality does not cover every state space model. State its restriction.
- Asymptotic linear cost can be slower at ordinary lengths. Require wall-clock evidence.

### moe

**Essence.** A mixture of experts stores many MLPs but runs only a few for each token, which separates the number of parameters from the arithmetic per token. The saving is real only if tokens spread evenly over experts, and training by itself pushes the other way.

**Question.** How can a model hold more parameters without paying to use them all, and what makes the choice of parameters learnable?

**Main result.** With $E$ experts and $k$ active, MLP parameters grow as $E$ and arithmetic as $k$.
- *Imbalance.* When $n$ tokens are routed, step time follows the busiest expert. With capacity $c\,nk/E$, overflow is dropped or delayed. Even uniform random routing with mean load $\mu$ and $c=1$ overflows a fraction of about $1/\sqrt{2\pi\mu}$: 5.0% at $\mu=64$, against 0.13% at $c=1.25$ (Poisson).
- *Why imbalance grows.* An unselected expert receives no gradient. For the classical mixture likelihood the gate gradient is $g_i-r_i$, prior minus responsibility, so an expert that explains the data better gains more of it.

**Sections.**
1. Introduction and history: Jacobs et al. (1991), hierarchical mixtures, Shazeer et al. (2017), Switch.
2. The mixture likelihood: gates, responsibilities, and why this loss makes experts compete where a squared error on the blended output makes them cooperate.
3. Sparse gating: top-$k$ selection, with the cost separation.
4. Gradients through a discrete choice: what is trained and what is not.
5. Load and capacity: the first part of the result.
6. Balancing: importance and load losses, Switch's loss, bias adjustment in DeepSeek-V3.
7. Design choices: $k$, expert size, shared experts, routed layers.
8. Communication and memory: all parameters must be stored and tokens must travel.
9. Evidence: scaling, equal-compute comparisons, and what experts specialise in.
10. Limits: hash routing nearly matches learned routing, so how much does the router learn?

**Appendix.** EM for mixtures of experts, noisy top-$k$ load estimate, Poisson calculation, distillation to dense models.

**Neighbours.** Covers the core of `expert-parallel`, whose page keeps the all-to-all exchange and placement. `block` owns the MLP. `chinchilla` owns scaling laws. `kv-cache` owns decoding, where MoE saves weight traffic only while a batch leaves some experts unused.

**Sources.**
- Bishop, PDF pp. 692-694, sec. 14.5.3, and Murphy, PDF pp. 491-494, sec. 13.6.2: the classical model.
- `jacobs91` pp. 1-4: competition against cooperation (OCR, check equations by eye).
- `sparsemoe` pp. 3-5 and 13: gating and balance. Without balancing losses, perplexity is 39.8, against about 35.6 with them (p. 13).
- `switch` pp. 5-8 and 11-15. `gshard` pp. 4-6. `deepseekmoe` pp. 5-7. `deepseekv3` p. 9, eq. 16. `mixtral`: expert analysis.
- `moe-scaling` pp. 5-10: gains shrink as the base model grows. `hashlayers` pp. 5-8: fixed routing.

**Open points.**
- Modern layers sum gated outputs inside a network, so the 1991 likelihood argument does not transfer directly. Hard selection does the separating. Say this explicitly.
- We derived the Poisson figures and checked them numerically. Real routing is correlated within a sequence, so overflow is worse.
- On WikiText-103 hashing beats Switch with the small dictionary (11.58 against 11.67) and loses with the large one (32.32 against 31.76). Report both.
- "Seven times faster" in Switch is time to a fixed quality against T5-Base.
- The scaling limits of Clark et al. come from fixed data and early routers. Look for a later study that revises them.
- "Experts are subject specialists" has weak support.

### chinchilla

**Essence.** Pretraining loss is well described by a floor plus one power-law penalty for finite size and one for finite data. A compute budget fixes the product of size and data, so the best model balances the two penalties, and small runs can locate that balance for a large one.

**Question.** The student can train a model of given size on given data, but cannot choose either for a fixed budget, or predict the loss before paying.

**Main result.** Let L(P,D) = E + A P^-a + B D^-b with A, B, a, b > 0, and C = 6PD. L has a unique minimiser on the budget, where aA P^-a = bB D^-b. So P* grows as C^(b/(a+b)), D* as C^(a/(a+b)), and L* - E falls as C^(-ab/(a+b)). Proof: at fixed C, L - E is a sum of two exponentials in log P, hence strictly convex.

**Sections.**
1. *Introduction and history.* Hestness 2017, Kaplan 2020, GPT-3, Chinchilla 2022.
2. *Compute of a training run.* Derives C = 6PD and its omissions, which gives the constraint.
3. *Power laws in one variable.* Kaplan's fits. A pure power law has no floor, so size and data need a joint model.
4. *The additive loss model.* Approximation error, finite-data error, entropy floor.
5. *Compute-optimal allocation.* Main result.
6. *Flatness of the optimum.* The second derivative shrinks with L* - E. A factor of two in P costs 0.005 nats at 5.9e23 operations and 0.002 at 3.8e25 (ours, refitted constants). Llama 3 observed this flattening.
7. *Estimating the exponents.* Envelope, isoFLOP and parametric fits, then Gopher against Chinchilla as the test.
8. *Why Kaplan and Chinchilla disagreed.* With the estimators known, the errors can be located.
9. *Other objectives.* Serving cost and repeated data change the constraint, and so the optimum.
10. *From loss to capability.* Loss is predictable, but exact-match accuracy is a nonlinear function of it (emergence).
11. *Limits.* Extrapolation, data quality, no accepted theory of the exponents.

**Appendix.** Attention in the operation count, derivation of the serving crossover, Bahri's four regimes, bootstrap of the refit.

**Neighbours.** Covers `kaplan-scaling`, `scaling-after-chinchilla` and `emergence`. Drop `training-compute`: it measures and dates runs, and should anchor `algorithmic-progress`, `compute-milestones`, `flops-dollar` and `power`. `generalisation` owns the error decomposition. `test-time-compute` owns the exchange with inference.

**Sources.**
- `understanding-...`, 5.2 p. 64: approximation and estimation error. No textbook on hand treats scaling laws. Murphy `pml-book` p. 572 only names the hypothesis.
- `kaplan`, 1.2 pp. 4-5, 6 pp. 14-17, C p. 22: laws, allocation, caveats.
- `chinchilla`, 3 pp. 5-8, D.2 p. 25: original.
- `bahri-scaling`, pp. 1-4: theory of the exponents.
- `chinchillafit`, pp. 1-4: refit. `porian-resolve`, pp. 1-2 and 3.1-3.5, and `pearce-reconcile`, pp. 1-2: the discrepancy.
- `llama3`, 3.2.1 pp. 7-8. `beyondchinchilla`. `dataconstrained`, 3.1 p. 4. `mirage`, 2 pp. 3-4. `emergent`, 5.1 p. 7.

**Open points.**
- The old chapter blames Kaplan's learning rate schedule. That was Hoffmann's hypothesis, and Porian et al. reject it: matching decay changed little, while last-layer cost, warmup and optimiser tuning moved the exponent from 0.84 to 0.50. Pearce and Song blame embedding parameters and small scale. Compare the two accounts.
- Hoffmann's third fit gives exponent 0.46, not 0.50, and the printed constants are rounded. Use the refit, and say it rests on data read from a figure.
- "Twenty tokens per parameter" is not constant in C unless a = b, and Llama 3 implies 41.
- Rosenfeld 2019 and earlier learning-curve work were not opened, so avoid "first".

### policy-gradients

**Essence.** The gradient of an expected reward is the expectation of reward times the gradient of the log probability of what was sampled. It needs no derivative of the reward. All later methods reduce the variance of this estimate or control how far one batch may be trusted.

**Question.** The student can differentiate a loss, but not an expectation over discrete samples whose distribution depends on the parameters.

**Main result.** For a finite-horizon process, a differentiable policy with fixed support and bounded rewards, grad J = E[sum_t grad log pi(a_t|s_t) (Q(s_t,a_t) - b(s_t))] for any b that does not depend on a_t. Proof: write the trajectory probability as a product, so the dynamics drop out of the score. A score has conditional mean zero, which removes past rewards and the baseline.

**Sections.**
1. *Introduction and history.* Learning automata, Williams 1992, Sutton et al. 1999, TRPO, PPO, language models.
2. *The score-function estimator.* One decision, three responses, exact against sampled gradient.
3. *The policy gradient theorem.* Extends it to sequences. For text the state is the prefix and transitions are deterministic.
4. *Variance and baselines.* Unbiased is not enough. Derive the variance-minimising constant, E[|g|^2 R]/E[|g|^2] with g the score. It equals E[R] only in special cases: with pi = (0.8, 0.1, 0.1) and R = (11, 10, 10) it is 10.14 against 10.80 (ours).
5. *Estimating the advantage.* The good baseline is unknown. Critic, temporal-difference residual, GAE, with their bias.
6. *Group baselines.* Repeated sampling of one prompt replaces the critic. Leave-one-out is unbiased, and the group mean scales the gradient by (G-1)/G.
7. *Reusing samples.* The performance-difference identity, importance ratios, and the error from keeping old state frequencies.
8. *Trust regions and PPO.* The improvement bound motivates a KL limit. Clipping is its cheap surrogate.
9. *Evidence.* PPO's ablation, Engstrom's code-level effects, REINFORCE against PPO for language models.
10. *Limits.* Exploration, credit assignment, vanishing gradients at near-deterministic policies.

**Appendix.** Proof of the improvement bound, natural gradient, GAE as a weighted sum, pathwise gradients, discounted infinite horizon.

**Neighbours.** Covers `ppo`. `grpo` should become its own anchor, covering `rlvr` and the core of `r1-generation`. Its argument is different: what a binary checked reward teaches, through mixed groups, normalisation by spread and length, checker errors, and whether RL adds ability or sharpens the base model. This chapter proves only the group-baseline identity. `rlhf` owns the KL-to-reference objective. The KL here is to the previous policy.

**Sources.**
- `suttonbarto`, 2.8 pp. 59-62, 13.1-13.4 pp. 343-352: standard derivation.
- `murphy-rl`, 3.1-3.3 pp. 51-67, 6.2.4 pp. 151-154: second textbook, with the language model case.
- `book___chapter11` (MDP book), Theorem 11.1 p. 53: the finite-horizon form used here.
- `williams92`, Theorems 1-2 pp. 5-8 [OCR]. `sutton99`, pp. 1-3: originals.
- `greensmith04`, Theorems 8-13 pp. 16-19: optimal baselines.
- `trpo`, Theorem 1 pp. 2-3, and `kakade02`, Theorem 4.1 p. 4 [OCR]: the bound. `agarwal-pgtheory`, 4.3 p. 16, Theorem 5.1 p. 18: convergence and vanishing gradients.
- `gae`, p. 5. `ppo`, 3 p. 3. `engstrom-ppo`. `backtobasics`, 2.3 p. 6, 3.2 pp. 8-9: later tests.

**Open points.**
- TRPO's bound assumes gamma < 1, and its constant diverges at gamma = 1, the usual choice for text. Find or derive a finite-horizon version. Text extraction drops epsilon from the constant, so read the page image.
- PPO's clipped objective is a lower bound on the importance-weighted surrogate, not on J.
- Credit: Sutton et al. cite Jaakkola et al. 1995 and independent work by Konda and Tsitsiklis. Kool et al. 2019 (leave-one-out) could not be downloaded.
- Greensmith's theorems concern Markov chains. Derive the independent-sample case directly.

### rlhf

**Essence.** Comparisons identify a reward only up to a shift per prompt. Maximising that reward minus a KL price reweights the reference model by the exponential of the reward. The learned reward is reliable only near the reference, so the distance travelled governs both the gain and the error.

**Question.** The student can maximise a given reward, but has none for "a helpful answer", and does not know why maximising a learned one eventually makes answers worse.

**Main result.** For beta > 0 and finite Z = E_ref[exp(r/beta)], E_pi[r] - beta KL(pi||pi_ref) = beta log Z - beta KL(pi||pi*), with pi* = pi_ref exp(r/beta)/Z. So pi* is the unique maximiser over all distributions. Proof: substitute log pi* and collect terms. Two corollaries organise the chapter. A shift of r by c(x) leaves pi* unchanged, so comparisons determine all that is needed. Inverting the formula gives r up to a shift, which is DPO.

**Sections.**
1. *Introduction and history.* Bradley and Terry, Christiano 2017, Ziegler 2019, Stiennon 2020, InstructGPT 2022.
2. *Supervised fine-tuning and its limit.* Imitation reproduces the demonstrators' mixture and cannot express "worse".
3. *Reward models from comparisons.* Bradley-Terry likelihood, identifiability up to a shift, agreement between judges.
4. *The KL-regularised objective.* Unconstrained maximisation collapses to one answer. Main result, with the three-answer example.
5. *Optimising it.* PPO on r - beta log(pi/pi_ref), and best-of-n as a method without training.
6. *Overoptimisation.* For small distances the proxy gain is sd(r) sqrt(2 KL), and the true gain is that times the correlation of proxy and true reward (ours, second-order expansion). Gao's fits give the turn that follows.
7. *Direct preference optimisation.* The inverse of section 4, and what is lost without fresh samples.
8. *AI feedback.* Replaces the judge, keeps the mathematics.
9. *Evidence.* InstructGPT, DPO against PPO, length bias.
10. *Limits.* Whose preferences, Borda aggregation, intransitivity.

**Appendix.** KL bound for best-of-n, Plackett-Luce rankings, gradient of the DPO loss, IPO, the Bayesian reading.

**Neighbours.** Covers the core of `sft`, `reward-models` and `constitutional`. `dpo` stays a satellite, since its theorem is a corollary here. As a long one it owns displacement, IPO, offline against online data and its own overoptimisation. `policy-gradients` owns PPO, `logistic` the loss, `softmax` the maximum-entropy view, `reverse-kl` mode seeking. This chapter owns best-of-n KL and Goodhart effects for `test-time-compute`.

**Sources.**
- `rlhf-book` (Lambert), 2 pp. 18-20, 5.1 p. 39, 8.1 p. 113, 14 p. 176, 15 p. 183: textbook.
- `murphy-rl`, 6.2.2 pp. 148-149, 6.2.4.10 pp. 154-155: second derivation.
- `christiano17`, 2 pp. 3-5. `ziegler19`, 2 pp. 2-3. `instructgpt`, 3.5 pp. 8-9: originals.
- `korbak-bayes`, pp. 1-3: theory. `siththaranjan`, Theorem 3.1 p. 6: Borda count.
- `overopt`, pp. 2-9. `dpo`, 4 pp. 4-5, A.1 p. 15. `ipo`, 4.2 p. 4. `xu-dpo-ppo`, Theorem 4.1 p. 3. `rafailov-overopt`: tests and rivals.
- `beirami-bon`, Lemma 2.3 and Theorem 3.1 p. 3.

**Open points.**
- Gao et al. use KL = log n - (n-1)/n for best-of-n as exact. Beirami et al. prove it is an upper bound, nearly tight when every response is improbable.
- Gao's "human" is a 6B reward model, its labels are noiseless, and the authors call the null result for the KL penalty sensitive to hyperparameters.
- The tilted form predates RLHF (control as inference). DPO cites earlier work, so credit it there.
- Equality of the DPO and RLHF optima needs Bradley-Terry, full support and unlimited data.
- Bradley and Terry 1952 and Zermelo's earlier model were not opened.

### test-time-compute

**Essence.** With fixed weights, computation can be spent in series, on a longer chain that computes functions a single pass cannot, or in parallel, on many attempts and a rule for choosing one. Parallel accuracy is the chance that a right answer was drawn times the chance that the rule picks it.

**Question.** The student can sample one answer from a model, but cannot predict what a hundred times more computation buys, or which way to spend it.

**Main result.** Let a question have success rate p per independent sample. Coverage is c(n) = E[1 - (1-p)^n], and accuracy is c(n) times the probability of correct selection given that a right answer is present. If the density of p behaves as K p^(b-1) near 0, with b > 0, then 1 - c(n) ~ K Gamma(b) n^-b. Each question improves exponentially fast, but the benchmark improves as a power law. Proof: near 0, (1-p)^n is close to exp(-np), and the integral is a Gamma function. A point mass at p = 0 sets a ceiling.

**Sections.**
1. *Introduction and history.* Game search, chain of thought, verifiers, o1.
2. *Serial computation.* A fixed-depth pass has bounded sequential depth. Written tokens act as memory, with the expressivity theorem and Wei's ablations.
3. *Error along a chain.* Accuracy q^k without recovery, which motivates several attempts.
4. *Coverage under repeated sampling.* Main result.
5. *Selection rules.* The rule fixes the limit as n grows. Voting converges to the mode of the answers, a learned verifier to its highest-scored answer, and only an exact checker follows coverage.
6. *Verifying steps.* Outcome against process scores. Checking prefixes gives (1-(1-g)^m)^k in place of 1-(1-g^k)^m, the case for search.
7. *Allocating a budget.* The marginal gain p(1-p)^n and adaptive allocation.
8. *Exchange with pretraining.* Snell's comparison and its dependence on traffic.
9. *Evidence.* Brown on MATH: 98.4% coverage, about 41% selected.
10. *Trained long chains.* Search inside one sequence, and s1's budget forcing.
11. *Limits.* Tasks without checkers, unfaithful chains, latency.

**Appendix.** Proof of the converse power law, circuit classes, non-monotone voting on mixed difficulty, Tree of Thoughts details.

**Neighbours.** Covers all five listed satellites and the core of `o1-generation`. `rlhf` owns overoptimisation by best-of-n. A `grpo` anchor would own training on these signals. `chinchilla` owns 6PD and serving cost. `gpt` and `decoding` own sampling and temperature.

**Sources.**
- `rlhf-book`, 5.2-5.3 pp. 44-49, 7 pp. 101-111, 9.3 p. 130: textbook.
- `murphy-rl`, 6.2.3.1 p. 149, 6.2.4.11 pp. 155-156: sampling as posterior inference.
- `cot`, 3.3 pp. 5-6. `selfconsistency`, 2. `gsm8k`, 4 and 5.1 pp. 8-10. `verifystep`, 3 p. 7. `tot`: originals.
- `li-serial`, Theorem 3.3 p. 9, and `merrill-cot`, Theorem 2 p. 7: serial theory.
- `schaeffer-monkeys`, Theorems 3.1-3.2 p. 5: the power law. `more-calls`, pp. 5-7: voting.
- `monkeys`, 3-4 pp. 7-10. `testtime`, 3.2 pp. 5-6, 7 pp. 14-15. `huang-selfcorrect`. `s1`: tests.

**Open points.**
- Snell's fourfold saving omits the cost of estimating difficulty, which used 2,048 samples per question (p. 6). The 14 times larger model had the same data, so it was not compute-optimal, and it answered greedily.
- Lightman's process and outcome models had different training sets, which the authors call not directly comparable. Uesato et al. found similar final-answer error for both kinds of supervision.
- Expressivity theorems show that suitable weights exist, not that training finds them. The impossibility side assumes bounded precision and standard circuit conjectures.
- The power law is asymptotic, and a benchmark is a finite set of questions, so it holds only over a range of n.
- The search formula assumes a perfect judge and independent steps.

### soft-labels

**Essence.** A teacher distribution specifies a logit difference for every pair of classes through $\log(p_i/p_j)=(v_i-v_j)/T$. Matching those probabilities determines the student's logits up to a common additive constant when both networks use the same temperature.

**Question.** Two teachers predict the same class with the same confidence. What can a student learn from the probabilities they assign to the other classes?

**Main result.** Fix $C$ aligned classes, finite teacher logits $v$, student logits $z$ and $T>0$. Write $p=\mathrm{softmax}(v/T)$ and $q=\mathrm{softmax}(z/T)$. The excess cross-entropy over $H(p)$ is $D_{\rm KL}(p\|q)$, so an unrestricted student minimises this soft loss exactly when all logit differences agree. For fixed logits as $T$ grows,
$T^2 D_{\rm KL}(p\|q)\to\|\tilde z-\tilde v\|^2/(2C)$,
where each tilde subtracts that vector's mean. Differentiate with respect to $z$ to obtain $(q-p)/T$. Expand each softmax around the uniform distribution and integrate along the segment from $v$ to $z$. The expansion is uniform on that fixed segment.

**Sections.**

1. **Introduction and history of model compression.** Begin with the cost of evaluating an ensemble. Trace ensemble compression, explicit logit regression in Ba and Caruana, and the temperature parameter in Hinton, Vinyals and Dean.
2. **Log odds under a change of temperature.** Compare $(5,2,0)$ and $(5,0,2)$ at temperatures 1 and 4. The two teachers reverse the odds of the alternatives while preserving the winning probability.
3. **Cross-entropy with a fixed teacher.** Use the equality condition for KL and the odds calculation to characterise every optimum. Explain what a restricted student can lose.
4. **Gradient scaling and centred logit regression.** Prove the limit. Combine the scaled soft loss with labelled cross-entropy at unit temperature and identify which gradient would otherwise vanish.
5. **Conditional distributions over incorrect classes.** Split KL into the binary divergence for the label versus the rest plus $1-p_y$ times the conditional divergence on the rest. Independent coefficients in decoupled distillation change this weighting.
6. **Evidence and limits of soft targets.** Hinton et al. report 146 versus 74 MNIST test errors for the smaller network without and with the auxiliary task at $T=20$. The study gives no small-network control with conventional regularisation. Ask which incorrect distinctions a confident teacher suppresses.

**Appendix.** Give the expansion remainder and a finite-temperature gradient table.

**Neighbours.** Cover `t-squared`, `decoupled` and the choice of outputs, features or relations in `families`. Leave feature alignment to `fitnets` and changing class lists to `affinity`.

**Sources.** Bishop, pp. 229-230, and Murphy, pp. 84-85 and 382, supply the softmax calculus. Hinton et al. (`hinton`, ledger `kd`), pp. 1-4, give the history, limiting gradient and MNIST comparison. Zhao et al. (`dkd`), pp. 3 and 5-6, give the KL decomposition, modified objective and CIFAR-100 controls.

**Open points.** The limit assumes fixed logits. A finite $T^2$ multiplier cannot equalise gradient norms across examples.

### affinity

**Essence.** Each image defines a distribution over the captions in its batch, and each caption defines one over the images. Matching both families of teacher distributions determines the student's score matrix up to one additive constant, even when the two models use different embedding widths.

**Question.** If the candidate classes change every batch, what can a smaller pair of encoders imitate, and which weights should initialise them?

**Main result.** For the same ordered batch of $B$ pairs, form $S_m=50U_mV_m^\top$ with unit rows for each model $m$. Let $P_m,R_m$ be its row and column softmaxes in image-by-text order. Average teacher-to-student cross-entropies over both directions and anchors. For a fixed teacher the student logit gradient is
$(P_s-P_t+R_s-R_t)/(2B)$.
Each excess loss is a nonnegative KL. For finite scores, zero excess requires and suffices for $S_s-S_t$ to be constant along every row and every column, hence constant on the whole grid. Apply the log-odds result twice. A narrower student may fail this condition. For $B=1$ the gradient vanishes. A common orthogonal transformation of both student towers preserves every score.

**Sections.**

1. **Introduction and history of image-text distillation.** Return to CLIP's off-diagonal cell. A second plausible caption gets zero target mass under the diagonal loss. DIME-FM uses a fixed teacher's conditional probabilities in both retrieval directions (v1, pp. 3-4). TinyCLIP combines this objective with weight inheritance and shrinks both towers.
2. **Bidirectional cross-entropy and identifiability.** Work the cell under both models, differentiate and prove the result. Add a different constant to each row to show what one direction misses.
3. **Feature regression and cached teacher embeddings.** With hard CLIP supervision on CC3M+12M, CLIP-KD's ViT-T/16 reaches 34.2% ImageNet top-1 with feature regression versus 31.9% with distribution matching. MobileCLIP stores teacher embeddings and crop parameters. Recompute the probabilities after shuffling because the denominators change.
4. **Manual and automatic weight inheritance.** Trace a compatible checkpoint through leading image channels and selected text layers. For automatic selection use the coupled masks derived in `structured`. Distinguish the source of weights from the teacher supplying targets.
5. **Progressive compression and recovery.** In Algorithm 1 the original teacher supervises every stage. Start with the previous checkpoint, optimise masks and weights for 3,000 steps, compact, then continue distillation. On LAION the stages retain 75%, 50% and 25% of the original parameters over 6, 16 and 16 epochs. The cuts therefore remove a quarter, a third and a half of the preceding model, respectively.
6. **Controlled comparisons and limits.** Read ImageNet top-1 within each ablation. Affinity gives 55.5% versus 53.4% for hard targets. Adding cross-modal terms reaches 56.2%. In a separate comparison, accuracy rises from 37.8% without inheritance to 54.0% with manual selection and 54.9% with learned masks. At two total epochs, going through 50% before 25% gives 49.0% versus 47.0% directly. Equal epochs allow different compute.

**Appendix.** Compare replay costs and design a loss-by-initialisation experiment.

**Neighbours.** Cover `clip-kd`, `mobileclip`, `inheritance` and `stages`. Leave launch settings to `repository`.

**Sources.** `tiny`, pp. 3-5 and 7-8, gives the method and Tables 2-4 and 6. `tiny-supp`, pp. 1-2, Figure 7 and Table 10, gives the scale sweep and mixtures. `clipkd`, pp. 3-5, and `mobileclip`, pp. 3 and 6, test alternatives. Derive the finite-batch result here using Bishop, pp. 229-230, and Murphy, pp. 84-85.

**Open points.** Use the retained fractions and epoch counts in Section 4.1. Algorithm 1 switches between retained and removed fractions. TinyCLIP Equation 1 and CLIP-KD Equation 10 sum the directions. Both released implementations average them, which halves the affinity term relative to a fixed mask penalty. Table 2's single-modality contrast differs from feature regression. Tables 2 and 3 give different ImageNet accuracies for apparently similar manual-inheritance runs (55.5% and 54.0%). Keep comparisons within each table. With the released integer stride, successive cuts from 12 to 9 and then 6 layers retain original layers 0 through 5, while a direct cut to 6 retains the even-indexed layers (`weight_inherit.py`, lines 81-86).

### structured

**Essence.** A binary gate on a hidden unit or attention head selects matching slices of adjacent linear maps. Removing those slices implements the gated function with smaller dense matrices, provided the residual width and each surviving head's width stay fixed.

**Question.** How can a student learn which weights to inherit under a shared parameter budget for two encoders?

**Main result.** With row inputs, elementwise activation $\phi$ and a binary mask retaining indices $J$, expand
$\phi(XW_1+b)\operatorname{diag}(m)W_2$
as a sum over hidden units. The surviving terms give exactly $\phi(XW_1[:,J]+b[J])W_2[J,:]$. Deleting one unit saves $2d$ weights and one bias at residual width $d$. Expand the attention output as a sum of independently computed heads followed by their output blocks. Removing one width-$d_h$ head deletes its query, key and value columns and matching output rows, saving $4dd_h$ weights before biases. Disable dropout for both comparisons. Equality holds with the masked network. Accuracy against the original remains an empirical question.

**Sections.**

1. **Introduction and history of pruning.** Start with Han et al.'s train, prune and retrain procedure. A scalar zero leaves the dense product's dimensions unchanged. Michel et al.'s head ablations suggest a unit of removal that changes them.
2. **Parameter counts and dense arithmetic.** At total attention width $d$ and intermediate width $f$, count $4d^2+2df$ projection weights and $2BN^2d$ additional attention multiply-accumulates. High cost alone gives no evidence of redundancy.
3. **Magnitude pruning and initialisation controls.** Rescale successive bias-free ReLU layers by $c$ and $1/c$ for $c>0$. The same function gives different magnitude rankings. Compare original and fresh initialisations under a fixed lottery ticket mask. TinyCLIP inherits trained values.
4. **Compaction of feed-forward layers and attention heads.** Prove both identities. Then trace a residual channel through all layers of one tower. Its shared mask must also cover normalisation and projections. Exact residual-width compaction requires normalising over the retained coordinates in both networks.
5. **Hard-concrete gates and expected parameter count.** For uniform $u$ in $(0,1)$, stretch $\sigma((\operatorname{logit}u+a)/b)$ to $[l,r]$ with $l<0<1<r$ and clip. For log parameter $a$ and temperature $b>0$, solving the positive-gate inequality gives $\sigma(a-b\log(-l/r))$. Sum survival probabilities over weights in both towers. Multiply only for independent gates.
6. **Learned masks and measured throughput.** Compare the retained image and text widths of 537 and 508 against 768 and 512. Table 9 averages head counts across layers, which explains the reported 9.3 heads. Use Michel et al.'s batch-size experiment and TinyCLIP's measured throughput to compare arithmetic savings with speed. TinyCLIP's automatically pruned 45M vision tower halves parameters and multiply-accumulates relative to its teacher and runs at 1.5 times the measured throughput.

**Appendix.** Derive the diagonal curvature criterion and work a shared-gate count.

**Neighbours.** Cover `redundancy`, `magnitude`, `lottery` and `learned-masks`. Return the compact checkpoint to `affinity` for recovery and subsequent cuts.

**Sources.** Bishop, p. 269, motivates curvature. Murphy, p. 558, gives head layout. `han`, pp. 3-5, `lottery`, pp. 2 and 4, and `prunedheads`, pp. 3 and 6-7, give controls. `concrete`, pp. 4-6, derives gate probabilities. `tiny`, p. 4, and `tiny-supp`, pp. 1-2, give the masks and retained dimensions.

**Open points.** Define $p,q$ as expected and target fractions removed. Equation 7 uses $p-q$ and its square. The pooled code uses $\max(q-p,0)$ and its square (`train.py`, lines 260-287). Equation 8 uses $p$ for the fraction kept. A deterministic mask can miss the expected count. The released prune routine also scales final projection weights by retained residual-width gates. The masked forward pass uses the retained coordinates for normalisation without scaling them. This code comparison has not been tested on a checkpoint.

### temperature

**Essence.** Multiplying fixed scores by $1/\tau>0$ preserves their order. The cross-entropy gradient depends both on this multiplier and on the probability mass remaining outside the winning class.

**Main result.** For $p=\mathrm{softmax}(s/\tau)$ and one-hot target $y$, differentiate the log normaliser to get $(p-y)/\tau$. With a unique correct winner and gap $\Delta>0$ to the runner-up, the gradient norm is $O(e^{-\Delta/\tau}/\tau)$ as $\tau$ decreases to zero. With a unique wrong winner its component grows as $1/\tau$. At high temperature the probabilities tend to uniform. Compare the first two possible labels for $(.8,.6,.1)$.

**Sections.** Temperature in contrastive learning. Score gaps and probability ratios. Gradient limits for correct and incorrect predictions. Fixed and learned scales. Transfer accuracy and calibration.

**Boundary.** Use SimCLR, pp. 2 and 7, Equation 1 and Table 5, and CLIP, p. 5, for learned scale. `soft-labels` varies both distributions. `affinity` uses inverse temperature 50, selected for an inherited ViT-40M/32 after one LAION epoch (`tiny-supp`, p. 1, Figure 7).

### representation

**Essence.** A choice of positive pairs specifies which variations a representation should suppress. Agreement between views alone admits a constant representation, so evaluating the encoder requires a separate test of what it retains.

**Main result.** Write $h=f(x)$ and $z=g(h)$. For conditionally independent, identically distributed views of one image $X$ with finite second moments, expected squared distance between their projections equals twice the expected trace of the conditional covariance. Independent images add $2\operatorname{tr}\operatorname{Cov}(E[z\mid X])$ by total covariance. Both distances vanish under constant output. A shared watermark can separate images without predicting the class. Fit a linear classifier on frozen $h$ and compare held-out accuracy with a probe on $z$.

**Sections.** Metric learning and triplet margins. Positive pairs and augmentation. Within-image and between-image variation. SimCLR batches and MoCo queues. DINO and collapse. Linear evaluation before and after projection.

**Boundary.** Use FaceNet, pp. 3-4, SimCLR, pp. 2-4 and 6, Figure 8, MoCo, pp. 2-4, and DINO, pp. 3-4 and 9. `infonce` derives the loss. A linear probe measures linear accessibility.

### fitnets

**Essence.** A student can predict an intermediate teacher activation through a learned regressor even when their channel counts differ. Fitting this regressor and the student prefix gives the full network an initialisation for output distillation.

**Main result.** Stack corresponding spatial sites as rows of student features $S$ and fixed teacher hints $H$. For widths $s,t$ choose an $s$ by $t$ adapter $A$. Differentiating $\|SA-H\|_F^2/2$ gives $(SA-H)A^\top$ at the guided layer. Train the prefix and adapter, discard the adapter, then optimise the whole student on labels and teacher outputs. At unequal resolutions specify which receptive fields correspond before comparing tensors.

**Sections.** Hint training for deep students. Spatial alignment and regression. Stage-wise optimisation. Activation maps and relational geometry. Contrastive representation distillation. Matched augmentations and training duration.

**Boundary.** Use FitNets, pp. 3-4, Equation 3 and Algorithm 1. Compare `transfer`, pp. 3-5, `rkd`, pp. 3-4, `crd`, pp. 3-4, and `patient`, pp. 4-7. The binary critic in `crd` differs from CLIP-KD's distribution loss. `affinity` matches cross-modal probabilities without an adapter.

### decoding

**Essence.** A model gives a distribution over texts, and returning one text needs a utility. The best output maximises expected utility under the model, which is the most probable text only when nothing but an exact match counts. If the goal is varied text, the output is a draw, and temperature and truncation change the distribution drawn from.

**Question.** The student can evaluate and sample p(y|x), but cannot say which text to return, or why the most probable one may be empty or repetitive.

**Main result.** For a bounded utility u, the best output is argmax_h E_{Y~p}[u(Y,h)]. With u = 1[Y=h] this is the mode, and its expected utility is only p(mode). Proof: the expectation of an indicator is a probability. Example (ours): the empty string has probability 0.10 and ten paraphrases 0.09 each, with utility 0.8 between paraphrases and 0 against the empty string. The mode is empty and scores 0.10. A paraphrase scores 0.74.

**Sections.**
1. *Introduction and history.* Viterbi, beam search, Bayes risk, nucleus sampling.
2. *Decoding as a decision.* Main result. Separates model error from search error.
3. *Searching for the mode.* The oldest utility. Viterbi needs a small state, but here the state is the whole prefix. Greedy and beam search on the two-step tree.
4. *Inadequacy of the mode.* Exact search tests the utility itself: empty translations, length bias and normalisation.
5. *Typical sequences.* Why this is no accident. For independent tokens with probabilities 0.6 and 0.4, the mode costs 0.51 nats per token and a typical draw 0.67 (ours).
6. *Minimum Bayes risk decoding.* Samples replace the mode, as candidates and pseudo-references. Self-consistency is exact match on the final answer.
7. *Temperature.* When a draw is the goal. Tempering tokens is not tempering the sequence, because local normalisers depend on the prefix. On the tree at T = 0.5, A has probability 0.69 by token and 0.58 by sequence (ours). As T falls to 0 these become greedy search and the mode.
8. *Truncation.* Temperature keeps the tail, and a tail of mass e is entered within n steps with probability 1-(1-e)^n. Top-k, nucleus and min-p adapt the cut differently.
9. *Evidence and choice of method.* Holtzman's table, translation, table of tasks and rules.
10. *Limits.* Repetition, metric bias, tuning.

**Appendix.** Hardness of the best string, sampling error of Bayes risk, exact depth-first search, sequence-level tempering by rejection.

**Neighbours.** Covers `decoder-sampling`. `gpt` owns ancestral sampling and only states the empty-translation result explained here. `softmax` owns the maximum-entropy view of temperature, `test-time-compute` voting accuracy and verifiers, `rlhf` best-of-n, `kv-cache` the cost of the loop.

**Sources.**
- `pml-book`, 5.1 pp. 197-199: decision theory. `bishop`, 13.2.5 pp. 649-651: Viterbi. `cs229`, pp. 206-207: sampling rules.
- `kumar-mbr`, pp. 1-3, and `nucleus`, 3 pp. 4-6: originals.
- `chen-rnnrec`, Theorems 8-11 pp. 6-8: hardness. `finlayson-degeneration`, Theorem 1 and Corollary 1 pp. 4-5: truncation.
- `catemptytongue`, pp. 2-5. `eikema-mode`, 4 p. 4, 7 pp. 6-9. `freitag-mbr`, pp. 6-10. `zhang-tradeoff`, 3 pp. 3-4: local against global temperature. `minp-critique`, pp. 1-2: tests.

**Open points.**
- Nucleus sampling only narrowly beats a tuned top-k (HUSE 0.97 against 0.94, p. 7), on GPT-2 Large.
- Eikema's Bayes risk loses to beam search on English-German news (31.5 against 34.9 METEOR, p. 7) and wins mainly with little data.
- Finlayson assumes a bound on the model's underestimation. This does not justify p = 0.9.
- Hardness is proved for ReLU recurrent networks, not transformers.
- Section 5 assumes independent tokens. Language needs an ergodic theorem.
- Not opened: MacKay 4.4 (typicality), Lowerre 1976 (beam search), Goel and Byrne 2000, the min-p paper.

### grpo

**Essence.** A checked answer gives one bit, so for each prompt the gradient of the success rate p is p(1-p) times the difference between the mean scores of right and wrong samples. Everything finer comes from the starting model and its parametrisation.

**Question.** The student can estimate a policy gradient, but cannot say what a reward of 0 or 1 teaches, which prompts teach it, or whether it can add an ability.

**Main result.** Let s = grad log pi(y|x), 0 < p < 1, and D = E[s|right] - E[s|wrong]. Then grad p = p(1-p) D. For G independent answers with a fraction q right, the group update is q(1-q) D^, or sqrt(q(1-q)) D^ after division by the spread, where D^ is the difference of group means. A uniform group gives zero. In expectation the first is (G-1)/G grad p. The second keeps the direction but reweights prompts, and tends to 2 grad arcsin sqrt(p) as G grows. Conditions: evaluated at the sampling policy, summed token scores, no KL term. Proof: E[s] = 0 splits grad p, and given q both groups are independent conditional draws (ours, checked by enumeration at G = 4).

**Sections.**
1. *Introduction and history.* STaR, DeepSeekMath, Tulu 3, R1.
2. *The gradient of a success rate.* Main result, first half.
3. *The ideal update.* Without a parametrisation, the `rlhf` tilt adds 1/beta to the log-odds of p and preserves proportions among right answers. Its limit is the starting model conditioned on success. Zero stays zero, and coverage cannot fall.
4. *Group estimation.* At p = 0.001 and G = 16, 1.6% of groups are mixed.
5. *Normalisation by the spread.* Changes the objective across prompts. At G = 16 it multiplies the weight p(1-p) by 3.7 at p = 0.01 and 1.9 at p = 0.5 (ours).
6. *Normalisation by length.* The effective reward (r-p)/length changes the direction and favours short right and long wrong answers.
7. *The full algorithm.* Clipping, KL term, Dr. GRPO, RLOO, DAPO.
8. *Checker errors.* The limit conditions on acceptance, not truth. Exploits of probability e reach a share e/(e+p): for e = 0.01, 2% at p = 0.5 and half at p = 0.01 (ours).
9. *Evidence.* R1-Zero, 15.6% to 77.9% on AIME 2024.
10. *Sharpening or new ability.* Section 3 against Yue and ProRL.
11. *Limits.* Uncheckable tasks, credit within an answer.

**Appendix.** Finite-group weights, Mroueh's recursions, the KL estimator.

**Neighbours.** Covers `rlvr` and the core of `r1-generation`, which keeps the stages, distillation and cost. `policy-gradients` owns the score identity, group-mean factor and PPO, `rlhf` the tilt and overoptimisation, `test-time-compute` coverage and step rewards.

**Sources.**
- `rlhf-book`, 6.2.8 pp. 72-74, 7.1 pp. 101-103, and `murphy-rl`, 6.2.4 pp. 151-153: textbooks.
- `deepseekmath`, 4.1 pp. 13-15. `tulu3`, 6 pp. 30-34. `r1`, 2 pp. 3-5: originals.
- `mroueh-grpo`, 2-5 pp. 2-9: theory.
- `drgrpo`, 3.1-3.2 pp. 5-8. `dapo`, pp. 3-7. `yue-rlvr`, 3.1 p. 6, 4.1 pp. 8-9. `prorl`, 4 pp. 6-8. `monitoring`, 2-3 pp. 4-9: tests.

**Open points.**
- A limited search found no published finite-group identity. Mroueh's weights use exact p and diverge near 0. Ours never exceed sqrt(G-1).
- Yue trained base models on GSM8K and MATH. ProRL started from an R1-distilled model with varied tasks, and lost coverage on some mathematics. Falling coverage contradicts the ideal update, so its cause must lie elsewhere.
- DeepSeekMath used GRPO with learned reward models, Tulu 3 used PPO, and R1-Zero added a format reward.
- Dr. GRPO also lengthens answers, only less. The base model already uses self-checking words (`drgrpo` p. 4).
- Not opened: STaR, Kool et al.

### roofline

**Essence.** A processor does arithmetic at one rate and moves data at another, so a program takes at least the longer of the two times. Which limit applies depends on one ratio of the program, operations per byte moved, compared with the same ratio of the machine. A GPU raises both rates by keeping thousands of threads waiting at once, which helps only programs with that much independent work.

**Question.** The student can count operations. Why does that count fail to predict run time, and what does?

**Main result.** Let a kernel do $W$ operations and move $D_i$ bytes across level $i$. With peak $P$ and bandwidths $\beta_i$, $T\ge\max(W/P,\max_i D_i/\beta_i)$. For one level, speed is at most $\min(P,\beta I)$ with $I=W/D$. If each resource can reach its peak alone, running them in turn takes the sum, so overlap gains at most a factor of 2 (with $k$ resources, $k$). Second result: by Little's law, sustaining $\beta$ at latency $\ell$ needs $\beta\ell$ bytes in flight. This is why GPUs hold many threads.

**Sections.**
1. Introduction and history: the memory wall, balance (Kung, Callahan), roofline (2008).
2. Throughput, latency and concurrency: Little's law gives the parallelism a fast memory requires.
3. SIMT execution: how a GPU supplies it. Warps, SMs, divergence, occupancy.
4. The memory hierarchy: capacity and bandwidth at each level, since the bound needs a named boundary.
5. Arithmetic intensity: counting $W$ and $D$, first for an elementwise kernel.
6. The roofline bound: main result, with the ridge point $P/\beta$.
7. Ceilings below the roof: too few warps, uncoalesced access, missing matrix units. Each lowers one named rate.
8. Several levels and several peaks: vector against matrix units, L2 against device memory.
9. Prediction and measurement: He's repeated multiplication on an A100, then profiling.
10. Limits: a bound, not a forecast. Intensity depends on the algorithm and the cache, which leads to `gpu-tiled-matmul`.

**Appendix.** Coalescing counts, occupancy arithmetic, energy per operation and access.

**Neighbours.** Covers `throughput`, `memory`, `bandwidth`, `arithmetic-intensity`, `simt`, `coalescing`. Add `cpu-gpu`, `warps`, `occupancy` and `profiling`, which have no anchor. `gpu-tiled-matmul` owns minimal traffic, `kv-cache` the decode ceiling, and `zero` links between GPUs.

**Sources.**
- `caqa-6e` pp. 339-342: roofline. Pp. 343-361: SIMT and GPU memory. Pp. 380-382: a CPU against a GPU. P. 877: Little's law. P. 61: energy.
- `roofline-paper` pp. 3-5: model and ceilings. Pp. 9-10: fallacies.
- `kung85` pp. 2-3: balance, the theory source.
- `ampere` pp. 15-16, 35-37: rates and sizes. `volta-latency`: latencies. `brrr`: the experiment. `cudabest`: coalescing.
- Second textbook: none on hand.

**Open points.**
- H&P call SIMD threads what NVIDIA calls warps. Give one mapping table, then use NVIDIA's terms.
- Williams et al. say "operational intensity", for traffic between cache and DRAM. H&P say "arithmetic intensity". State ours.
- The factor of 2 assumes that peaks are attainable and that no launch or latency cost exists. A slow kernel does not refute the bound.
- A100 needs 622 KB in flight at an assumed 400 ns. Find a measured A100 latency.
- Section 3 carries nearly all the new hardware vocabulary. If it exceeds a quarter of the chapter, move divergence out.

### gpu-tiled-matmul

**Essence.** Multiplying matrices uses each input entry many times, and traffic is saved only if those uses happen while the entry is in fast memory. The geometry of the product limits how much $M$ words can do, so $n^3$ multiply-adds need about $2n^3/\sqrt M$ transfers. A square tile of the output, held in place, attains this.

**Question.** Tiling clearly helps, but how large should a tile be, and could another ordering do better?

**Main result.** Any order of the $n^3$ multiply-adds of the ordinary algorithm, on a machine with $M$ words of fast memory, reads at least $2n^3/\sqrt M-2M$ words (Smith et al., theorem 3.7, for $C\leftarrow C+AB$).
- *Proof.* Cut the run into segments of $R$ reads. A segment sees at most $M+R$ entries of $A$, $B$ and $C$. By Loomis-Whitney, $N_A,N_B,N_C$ entries allow at most $\sqrt{N_AN_BN_C}\le((M+R)/3)^{3/2}$ products. Count segments, then choose $R=2M$.
- *Attained* to leading order: hold a $b\times b$ tile of $C$ with $b\approx\sqrt M$, and stream one column of $A$ and one row of $B$ at a time.
- *Corollary.* If compute grows by $\alpha$ against bandwidth, balance needs $\alpha^2$ more memory (Kung).

**Sections.**
1. Introduction and history: blocked algorithms, Hong and Kung (1981), Irony et al. (2004), the sharp constant (2017).
2. Traffic of the naive product: up to $2n^3$ reads, so 550 GB for $n=4096$ in float32.
3. Loop order and blocking: a tile of side $b$ gives $2n^3/b$. Is that the best form?
4. The communication lower bound.
5. An optimal schedule: which matrix stays, and the $\sqrt3$ lost by holding three full tiles.
6. Balance and tile size: join the bound to the roofline.
7. The GPU kernel: blocks, shared memory, two barriers, sums in registers.
8. Several levels: when one SM's tile is too small, tile again for L2.
9. Tensor cores: faster arithmetic raises $\alpha$, so tiles must grow.
10. Evidence: NVIDIA's staged kernels, and Goto's algorithm against the bound.
11. Limits: Strassen, sparse inputs, small matrices.

**Appendix.** Loomis-Whitney proof, reduction to fused multiply-adds, pebble game, CUDA listing.

**Neighbours.** Covers `naive-matmul`, `cache-tiled-matmul`, `shared-memory`, `tensor-cores`. Add `cuda-kernel`, `cuda-blocks`, `synchronisation`. `triton` stays a satellite. `flashattention` reuses the segment argument. `ptq` owns formats.

**Sources.**
- `caqa-6e` pp. 139-141: blocking, with $2N^3/B+N^2$. Pp. 592-594: systolic arrays, the tensor core's relative.
- `hongkung` pp. 2-3, 6: pebble game and the $n^3/\sqrt M$ order.
- `smith-lb` pp. 3-8: proof and schedules. `ballard11` pp. 1-5: generalisation. `kung85` pp. 1-4: balance.
- `cudabest`: staged kernel timings. `ampere` pp. 15-24, 35-37.

**Open points.**
- With $p$ SMs, sum the bound over them, with $M$ per SM. We derived this. Loads may be served by L2, so it bounds traffic into SMs, not device memory.
- On an A100 in float16, balance against device memory needs $b\approx401$, or 315 KB, above the 192 KB of shared memory. Against L2 it needs about 87 (`ampere` p. 35: 5120 bytes per cycle).
- The bound excludes Strassen and recomputation. "Optimal" always needs "for the ordinary algorithm".
- Irony et al. was not opened. Their credit comes from `smith-lb` p. 5.

### flashattention

**Essence.** Attention has small inputs and a small output but a quadratic intermediate, and the intermediate need never leave the chip. Softmax seems to forbid this, because each weight needs its whole row. A running maximum and sum per query remove the obstacle exactly, so traffic falls while arithmetic stays quadratic.

**Question.** Can exact attention run without storing its $N\times N$ matrix, and how little data can it move?

**Main result.** For one head of width $d$ and $M$ words of fast memory.
- *Exactness.* After any set of keys, keep $m=\max_j s_j$, $\ell=\sum_j e^{s_j-m}$ and $u=\sum_j e^{s_j-m}v_j$. Two such states merge by rescaling to the larger maximum. The merge is associative, so $u/\ell$ is the softmax output for every tiling (induction).
- *Traffic.* Holding $b$ queries and their outputs while all keys and values stream past reads about $2N^2d/b$ words. With $b\approx M/2d$ this is $\Theta(N^2d^2/M)$.
- *Optimality.* For $M\ge d^2$, no schedule using ordinary matrix products does better by more than a constant (Saha and Ye). A segment with $O(M)$ words sees $O(M/d)$ whole rows, so it completes $O(M^2/d^2)$ scores. Partial scores add only $O(M)$.

**Sections.**
1. Introduction and history: approximate attention cut arithmetic but often not time.
2. Traffic of materialised attention: about $4N^2$ words forward.
3. Tiling two chained products: possible at once without softmax.
4. Online softmax: the first result removes the obstacle.
5. The algorithm and its traffic: second result.
6. The lower bound: third result. Attention beats the matrix-product bound $N^2d/\sqrt M$ by $\sqrt M/d$, because the scores are never output.
7. The backward pass: rebuild scores from $m$ and $\ell$. More arithmetic, less time.
8. Measured gains.
9. After traffic: versions 2 and 3 attack non-matrix work, warp partition and idle units. The bottleneck moved, as the roofline predicts.
10. Limits: quadratic arithmetic, short sequences, no returned weights.

**Appendix.** Backward derivation, block-sparse variant, fast-multiplication bound, FlashAttention-4.

**Neighbours.** Covers `attention-io`, `attention-matrix`, `attention-tiling`, `softmax-tiling-problem`, `online-softmax`, `flashattention-backward`, `-2`, `-3`, `-later`. `linear-attention` changes the function. `checkpointing` owns recomputation. A0 is multi-head attention, so stay with one head and give no module, head reshaping or mask plumbing.

**Sources.**
- No textbook on hand covers it. `caqa-6e` pp. 139-141 gives blocking.
- `flash` pp. 5-6, 23-24: algorithm, theorem 2, figure 2. `online` pp. 3-4: the merge.
- `attention-io-lb` pp. 3, 8-10: optimality.
- `flash2` pp. 1-5, `flash3` pp. 1-6 and 9: later bottlenecks. `flash4`.

**Open points.**
- The original's proposition 3 only excludes improvement for *all* $M$ at once, from the size of the input and output. Credit optimality to Saha and Ye.
- Theorem 2 gives materialised attention $\Theta(Nd+N^2)$ for all $M\ge d$. For $M<d^2$ this conflicts with the matrix-product bound. State $M\ge d^2$.
- Figure 2's 66.6 GFLOPs is below one dense $QK^\top$ for the stated batch (137). Quote traffic and time, and flag the count.
- "Exact" means in real arithmetic.
- Our loop holds queries, as in version 2. Algorithm 1 holds keys. Traffic has the same order.

### zero

**Essence.** A training step can be split across GPUs by examples, by the width of each layer or by depth, and each cut sends a different tensor. Splitting by examples sends the least when batches are large but copies the whole training state. ZeRO removes the copies by giving each parameter's update one owner, and its first two stages add no traffic.

**Question.** A model's training state does not fit on one GPU. What should be divided, and what does each choice cost?

**Main result.** Let $N$ GPUs train $\Psi$ parameters.
- *All-reduce.* Without compression, some GPU must communicate at least $2\frac{N-1}N\Psi$ numbers. For each number, $N-1$ messages are needed to form the sum and $N-1$ more to spread it. A ring attains this as a reduce-scatter followed by an all-gather.
- *ZeRO.* If the update acts on each coordinate separately, it can run between the halves on $\Psi/N$ coordinates per GPU. The iterates are unchanged, traffic stays $2\Psi$, and state falls from $16\Psi$ bytes to $2\Psi+14\Psi/N$. Sharding the parameters too gives $16\Psi/N$ for $3\Psi$ traffic.

**Sections.**
1. Introduction and history: data parallel SGD, model parallelism, ZeRO (2019).
2. Memory of a training step: the 16 bytes, and activations separately.
3. Links and the cost model: time $a+V/\beta$ per message.
4. Collectives and the all-reduce bound: first result.
5. Data parallelism: identical iterates, and the tokens needed per GPU.
6. Sharding the state: second result, in three stages.
7. Tensor parallelism: cut the width when one layer or batch is too large.
8. Pipeline parallelism: cut the depth. Idle share $(K-1)/(M+K-1)$ for $K$ stages and $M$ microbatches.
9. Choosing the cut: one table of operations per byte sent.
10. Evidence: ZeRO's memory table, FSDP, Megatron's combinations.
11. Limits: latency, stragglers, failures, activations.

**Appendix.** Ring trace, tree algorithms, FSDP prefetching, interleaved schedules, activation partitioning.

**Neighbours.** Covers `collectives`, `data-parallel`, `tensor-parallel`, `pipeline-parallel`, `fsdp`. Add `interconnects`. Title it "Distributed training and ZeRO", keeping the id. `moe` owns `expert-parallel`, `sgd` batch size, `checkpointing` activations, `ptq` precision.

**Sources.**
- `caqa-6e` pp. 987-988: bisection bandwidth. P. 649: all-reduce exercise. No book on hand covers ZeRO.
- `ring` pp. 4-10: bound and algorithm.
- `zero-paper` pp. 7-14: state, stages, traffic.
- `megatron` pp. 4-5, `gpipe` pp. 4-5, `megatron2` pp. 2-4: the other cuts.
- `fsdp-paper` pp. 3-10: practice. `scaling-gpus`: parallelism rooflines.

**Open points.**
- Table in section 9, derived by us for float16, an MLP width of $4d$, $T$ tokens per GPU (data) and full overlap: data $1.5T$, tensor $4.5d/N$, pipeline $18dL/N$ operations per byte sent. H100 balance on NVLink is about 2,200, so width 4,096 supports about 8 GPUs. Check against `scaling-gpus`.
- The old chapter needs 2,200 tokens, since it overlaps only the backward pass. Full overlap gives 1,466. Choose one.
- The bound covers all-reduce, not training. We found no proof that $3\Psi$ is minimal for stage 3.
- "Unchanged" fails for optimisers that couple coordinates, and for rounding.
- Ring counts leave out latency, which grows with $N$.

### training-compute

**Essence.** Training compute counts the operations of a training run, which makes runs on different hardware comparable. The count is usually an estimate, from the model or from the hardware. Its growth splits into spending, hardware and duration, while better algorithms change how much the same count achieves.

**Question.** How can the size of an unpublished training run be estimated, and what share of progress does compute explain?

**Main result.**
- *Two estimators.* $C=6P_{\text{active}}D$ from the model, and $C=ntFu$ from $n$ chips, time $t$, peak $F$ and utilisation $u$. Knowing both determines $u$. In logarithms, errors and growth rates add.
- *When algorithmic progress is one number.* Let $C_i(\ell)$ be the compute that method $i$ needs for loss $\ell$, with strictly decreasing loss curves. The saving $C_0(\ell)/C_1(\ell)$ equals a constant $A$ at every $\ell$ exactly when $L_1(C)=L_0(AC)$, a pure shift in $\log C$. For $L_i=E+k_iC^{-\gamma_i}$ the saving varies as $(\ell-E)^{1/\gamma_1-1/\gamma_0}$, so different exponents make it depend on scale. Proof: invert the curves.

**Sections.**
1. Introduction and history: Amodei and Hernandez (2018), then Sevilla et al. (2022).
2. Definition and scope: final run, operation type, precision, omissions.
3. Estimation from the model: uses `chinchilla`'s count, corrected for sparse and convolutional layers.
4. Estimation from the hardware: utilisation, bounded by the roofline.
5. Agreement: GPT-3, and Llama 3.1 405B with $u\approx0.35$.
6. Growth over time: log-linear regression, and why threefold errors barely move a slope over a decade.
7. Decomposing growth: spending, operations per dollar, duration, utilisation.
8. Power and energy: $E=\bar p\,t\cdot\mathrm{PUE}$, the physical constraint on the same product.
9. Algorithmic progress: second result, then the measurements.
10. Compute and capability: milestones, and why a correlation of dated systems is not a causal effect.
11. Limits: post-training, synthetic data, disclosure.

**Appendix.** AlexNet by layer, regression standard error, cost model, carbon.

**Neighbours.** Covers `algorithmic-progress`, `compute-milestones`, `flops-dollar`, `power`. `chinchilla` owns $6PD$ and allocation, `emergence` thresholds, `test-time-compute` inference.

**Sources.**
- `caqa-6e` pp. 36-37, 90: the end of Dennard scaling. Pp. 515-516: PUE. P. 61: energy per operation. No second textbook.
- `computetrends` pp. 1-6, 16, 24: original dataset, regressions and weaknesses.
- `patterson` pp. 5-6, 18: GPT-3 inputs. `llama3`, `llamacard`.
- `trainingcost` pp. 1-5: cost grows 2.4 times a year (90% interval 2.0 to 2.9).
- `algoprogress` pp. 1-8: compute for fixed performance halves about every 8 months (95% interval 5 to 14).
- `gundlach25` pp. 1-5: tests that figure and finds scale dependence. `epochgrowth`, `epochtrends`: current rates.

**Open points.**
- The two GPT-3 estimates are not independent if OpenAI's 24.6 TFLOP/s was computed from the operation count. Find out. Patterson et al. p. 18 only reports it.
- Regression averages out independent errors, but not a shared bias in $u$ or selection of record runs.
- Halving in 8 months assumes the pure shift. `algoprogress` p. 8 already warns of scale dependence.
- Dividing Epoch's compute growth by cost growth mixes different samples. Treat it as a check only.
- The equivalence is elementary. We did not search for its first statement.
- Dated rates expire, so give the date in the text.

## Older entries

These plans for Parts 4, 8 and 5 were made for shorter chapters. Their math, page references and boundaries still help, and an anchor entry above replaces the older one. Page numbers count PDF sheets from 1. Each lowercased paper id names a copy at `.sources/<id>/paper.pdf`. Use ledger ids `kd` for hinton and `transformer` for attention.

### Part 4. Contrastive learning

Use [SimCLR](https://arxiv.org/pdf/2002.05709), [FaceNet](https://arxiv.org/pdf/1503.03832), [CPC](https://arxiv.org/pdf/1807.03748), [MoCo](https://arxiv.org/pdf/1911.05722), [CLIP](https://arxiv.org/pdf/2103.00020), [SCAN](https://arxiv.org/pdf/1803.08024), [debiased](https://arxiv.org/pdf/2007.00224), [SigLIP](https://arxiv.org/pdf/2303.15343) and [LLaVA](https://arxiv.org/pdf/2304.08485).

### Batch 1. What counts as a match?

### representation

**Core.** Two photos of one object differ in ways that need not matter for recognition. Pairing views rewards shared cues, but the easiest shared cue can be a watermark. Measure what survives with a frozen encoder.

**Form.** Heavy. Compare two choices of views and a linear probe.

**Math.** Define h=f(x), z=g(h). Under independent transforms given x, compare expected within-image squared distance with the independent-image value. A constant z gives zero for both. Fit only Wh+b on labelled training examples and evaluate on held-out images.

**Resources.** SimCLR pp. 2-3 sec. 2.1 and linear evaluation protocol for h versus z, p. 6 sec. 4.2 Fig. 8 for the head ablation.

**Figures.** Draw four points grouped by colour or shape under two pairing rules.

**Boundaries.** Recall dot products and explain augmentation in one sentence. Leave the loss to infonce. A probe tests linear accessibility only.

### triplet

**Core.** A nearest neighbour can win by an arbitrarily narrow gap. Requiring a margin gives a training signal until the positive wins by enough, so sampling decides how often learning occurs.

**Form.** Light. Work one active and one inactive triplet.

**Math.** For anchor a define Dp and Dn as squared distances to positive p and negative n. Expand max(0,Dp-Dn+m) for m>0 on unit vectors into max(0,2a dot (n-p)+m). Semi-hard means Dp<Dn<Dp+m. Show the zero gradient outside the hinge.

**Resources.** FaceNet pp. 3-4 secs. 3.1-3.2 Eqs. 1-4 for the constraint and mining rule.

**Figures.** Plot loss against Dn with Dp=.4 and m=.2, marking both breakpoints of the semi-hard region.

**Boundaries.** Recall the SVM hinge. Metric-learning covers neighbours. Squared and ordinary distance margins differ.

### infonce

**Core.** A labelled class vocabulary is unnecessary when we know which candidate accompanied a query. Randomise its position and the index becomes a classification target. The optimal score discounts candidates that occur often anyway.

**Form.** Heavy. Work a three-way row, then derive the Bayes rule.

**Math.** Recall cross-entropy as expected negative log probability. For one uniform positive slot drawn conditionally on x and K-1 independent marginal draws, divide each slot likelihood by the product of marginals on their support. Normalise p(y|x)/p(y) across slots. Set exp(s) proportional to this ratio and derive logsumexp(s)-s_positive. Equal scores cost log K.

**Resources.** CPC pp. 3-4 sec. 2.3 Eqs. 4-5 for sampling and posterior. MoCo p. 2 Eq. 1 for dot-product scores.

**Figures.** Draw the posterior for ratios 6, 2, 1 beside the uniform row.

**Boundaries.** Use softmax. Leave false matches to noise. The density ratio argument depends on the sampler and does not make a finite encoder optimal.

### temperature

**Core.** The best match stays first as the temperature falls, yet an error becomes more expensive. The score gradient combines probability concentration with an explicit inverse temperature, so a clear win and a clear loss react differently.

**Form.** Light. Derive both limits and tabulate two rows.

**Math.** For fixed scores s and tau>0, p=softmax(s/tau). Differentiate logsumexp to get (p-y)/tau. For a unique winner the gradient for a correctly ranked target decays exponentially up to the inverse factor as tau approaches zero, while a wrong winner's component grows as 1/tau. At large tau, p tends to uniform.

**Resources.** SimCLR p. 2 Eq. 1 and p. 7 Table 5 for scale and transfer. CLIP p. 5 sec. 2.5 for learned temperature.

**Figures.** Plot gradient norms for scores (.8,.6,.1) with either of the first two targets, tau=.02 to 1.

**Boundaries.** Recall infonce. Keep two softened distributions for t-squared. A positive scale preserves ranks, not calibration.

### simclr

**Core.** A model can match two crops by their colour statistics. Randomising colour independently makes that shortcut less reliable, and the choice of transforms becomes part of the supervision.

**Form.** Heavy. Walk through a three-image batch and read the augmentation ablation.

**Math.** For B distinct images sample two views each. Unit-normalise projected features, mask the self score and apply infonce to each ordered anchor with its sibling as target. Average 2B terms with 2B-1 candidates each. At B=1 the loss vanishes.

**Resources.** SimCLR pp. 2-3 Eq. 1 and Algorithm 1 for pairing, p. 4 sec. 3.1 Fig. 5 for joint transformations, p. 6 Fig. 8 for probe placement.

**Figures.** Draw a 6 by 6 mask with separate self and sibling marks.

**Boundaries.** Recall random augmentation and representation. MoCo changes the candidate pool. Removing the diagonal here would remove the positive in CLIP.

### moco

**Core.** A large candidate set normally requires encoding many images per update. A queue reuses old keys, and a slowly changing key encoder limits how much their coordinates drift.

**Form.** Heavy. Trace two updates and account for memory and age.

**Math.** With unit queries and detached keys use one current positive and K queued negatives. Update key parameters by m times old plus (1-m) times query parameters, 0<=m<1. Unroll to geometric weights. For K divisible by global batch B, replace B keys per step and retain K/B batches in Kd numbers.

**Resources.** MoCo pp. 2-4 secs. 3.1-3.3 Eqs. 1-2 and Algorithm 1 for update order and shuffled batch normalisation, p. 5 Fig. 3 for K.

**Figures.** Draw an eight-slot FIFO with B=2 and age labels before and after insertion.

**Boundaries.** Recall exponential averaging. Contrast SimCLR's live keys. Updating parameters never refreshes stored vectors.

### Batch 2. Language as supervision

### clip

**Core.** A caption can describe several attributes without a fixed class list. Two encoders can score every pairing after one pass per input, and training in both directions asks each modality to distinguish its alternatives.

**Form.** Heavy. Trace the towers, work a non-symmetric matrix and cost the comparison.

**Math.** Project pooled image and end-of-text features to common width d and normalise nonzero rows U,V. Form S=exp(t)UV^T in O(B^2 d). Average the two mean diagonal cross-entropies on S and its transpose. Derive dL/dS=(rowsoftmax(S)+colsoftmax(S)-2I)/(2B).

**Resources.** CLIP pp. 4-5 secs. 2.3-2.5 and Fig. 3 for pooling, projections, learned scale and axes.

**Figures.** Draw three pairs feeding one grid. Label one cell with its two different probabilities.

**Boundaries.** Recall ViT and block pooling choices. Unlike SimCLR the diagonal is the target. Transpose before normalising.

### zero-shot

**Core.** A new category usually needs fitted weights. A text encoder can supply that weight immediately, and a description can disambiguate a class name such as boxer.

**Form.** Heavy. Build a two-class classifier, then change one prompt.

**Math.** For C classes average unit template embeddings per class and normalise each nonzero mean to form C by d weights W. Score unit image rows by UW^T/tau. Prove equivalence to a bias-free linear head and show how adding a class changes probabilities even when old logits stay fixed.

**Resources.** CLIP p. 6 sec. 3.1.2 for cached weights and pp. 7-8 sec. 3.1.4 for prompt ensembles. Specify the averaging convention in the example.

**Figures.** Draw two prompt vectors, their mean and its unit direction for each class.

**Boundaries.** Leave CIFAR to a1. Zero-shot excludes fitting on target labels. Choosing templates on test scores leaks labels.

### metrics

**Core.** A class prediction has one reference index, while a retrieved caption can be one of several valid answers. Counting queries with a hit makes the retrieval direction and gallery part of the result.

**Form.** Light. Score one rectangular gallery by hand.

**Math.** Define top-1 as mean indicator of correct argmax. For nonempty relevance sets Rq average the indicator that min rank over Rq is at most K, using one-based ranks and a fixed tie rule. Reverse the relation and recompute over captions. State gallery size, split and averaging unit.

**Resources.** SCAN p. 9 sec. 4 and sec. 4.1 for the hit convention and splits, p. 10 Table 1 for directions. CLIP p. 7 Table 1 for classification.

**Figures.** Draw two images and five ranked captions with unequal reference counts.

**Boundaries.** Recall held-out evaluation. Data preserves IDs. One of five valid hits gives success here, not fractional set recall.

### noise

**Core.** Web pairing can attach an irrelevant caption or leave a second valid caption unmarked. In the latter case the diagonal loss actively pushes down a good match, especially when it scores highly.

**Form.** Heavy. Audit a duplicate and compare two target conventions.

**Math.** For row probabilities p, an unmarked j has logit derivative p_j. With m marked positives uniform CE gives p_j-1/m on them. Differentiate negative log total positive mass to get p_j-p_j/sum_positive(p) there. Compare their demands when two positives have unequal scores.

**Resources.** CLIP p. 3 sec. 2.2 for collection. Debiased p. 3 sec. 3.1 Eqs. 2-3 for same-class contamination. Derive the two multi-positive alternatives here.

**Figures.** Draw a repeated-image row under the three gradients.

**Boundaries.** Use metrics for relevance. A semantic collision need not share an ID. The latent-class model gives no web noise rate.

### siglip

**Core.** Softmax couples the scores in each row. Binary supervision lets each pair contribute separately, which allows blocks of scores to be discarded after use but exposes a large class imbalance.

**Form.** Heavy. Derive the bias baseline and trace two chunks.

**Math.** For labels z=+1 on diagonal and -1 elsewhere set a=scale*cosine+b. Sum softplus(-za) over pairs and divide by B. Derive (sigmoid(a)-indicator_positive)/B. With zero similarities and B>1 the best constant bias is -log(B-1). Distinguish that calculation from the paper's initialisation.

**Resources.** SigLIP pp. 3-4 secs. 3.2-3.3 for loss and exchange, p. 9 sec. 4.9 Table 4 for bias ablation.

**Figures.** Draw two devices exchanging text blocks and accumulating scalar sums.

**Boundaries.** Recall logistic regression. No global denominator is needed, but all B squared scores still cost work and pairs share parameters.

### vlm

**Core.** A retrieval score can select a sentence but cannot generate a missing one. Projecting patch features into the decoder's input space lets each answer token depend on local visual evidence and earlier words.

**Form.** Heavy. Follow the original LLaVA connector and both training stages.

**Math.** Map N by d_v visual features through a d_v by d matrix in row notation. Insert the N vectors into the prompt. Factor answer likelihood into causal conditionals and sum negative log probabilities on answer positions. Trace gradients with only the projection trainable, then with the language model trainable too.

**Resources.** LLaVA pp. 4-5 secs. 4.1-4.2 Eqs. 1-3 for the projection, dialogue layout and training schedule.

**Figures.** Draw an image, two prompt tokens and two answer tokens with separate attention and loss masks.

**Boundaries.** Recall GPT shifting. CLIP supplies the vision backbone. A pooled similarity scalar cannot substitute for the patch sequence.

### Part 8. TinyCLIP

Use [tiny](https://arxiv.org/pdf/2309.12314), [clipkd](https://arxiv.org/pdf/2307.12732), [vit](https://arxiv.org/pdf/2010.11929) and [mixed](https://arxiv.org/pdf/1710.03740). Code paths start at [repo ad981bf](https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c), cached in `.sources/repo/TinyCLIP`. These are source readings. No training results have been measured here.

### Batch 3. Evidence and starter tasks

### paper

**Core.** Shrinking both towers changes the loss, starting weights and training schedule at once. Read one controlled comparison per decision before judging the final checkpoint. Each table answers a narrower question than the headline result.

**Form.** Heavy. Build an evidence table with controls, intervention, metric and missing comparison.

**Math.** Preview affinity as matching both conditional distributions, inheritance as copying a subnetwork and stages as successive reductions. Compute ImageNet percentage-point differences within rows of evidence. Compare 55.5 against 53.4 for loss, 54.0 and 54.9 against 37.8 for initialisation, and 49.0 against 47.0 at equal total epochs. Never add the gains.

**Resources.** Tiny p. 3 sec. 3.1 Eqs. 1-3 for targets, pp. 4-5 sec. 3.3 and Algorithm 1 for stages, p. 6 Table 1 for model names, p. 7 Tables 2-4 and p. 8 Table 6 for controls. [tiny-supp](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf) p. 1 Appendix A Fig. 7 reports the sweep that selects inverse temperature 50 for the inherited ViT-40M/32 after one LAION epoch. Appendix B Table 8 gives the training settings. Clipkd p. 5 Table 1 supplies the feature alternative.

**Figures.** Draw three paired comparisons with separate baselines and epoch labels.

**Boundaries.** Recall noise. Leave the matched experiment to clip-kd. Tiny's single-modality contrast in Table 2 differs from feature MSE. The best scale in this one-epoch sweep need not transfer to another batch size.

### a0

**Core.** Attention can mix examples while returning exactly the expected shape. A reference with identical parameters lets the student isolate the first disagreement before adding the second residual branch.

**Form.** Heavy. Give an interface, test fixtures and graded hints only.

**Math.** Specify batch-first input and output B by N by d, h equal heads with h dividing d, per-head weights B by h by N by N and two pre-LN residual branches. Require agreement with torch.nn.MultiheadAttention on unmasked float64 inputs at absolute tolerance 1e-8 with dropout off and identical biases. Test B=2,N=5,d=12,h=3, batch independence, gradients and a zero-branch identity.

**Resources.** [torchmha](https://docs.pytorch.org/docs/2.9/generated/torch.nn.MultiheadAttention.html) forward parameters and outputs for batch_first and average_attn_weights. Vit p. 4 sec. 3.1 Eqs. 2-3 for block order.

**Figures.** Draw empty checkpoints for per-head weights, attention output and each residual output.

**Boundaries.** Refer back to heads and block. Hints progress from naming axes to comparing a single example to checking parameter parity. Averaged weights can hide a head swap.

### a1

**Core.** A plausible accuracy can conceal a class-order mistake. Fixed text weights let the student test the mapping between names and indices separately from image preprocessing.

**Form.** Heavy. Specify two evaluation runs and independent checks with graded hints.

**Math.** Use OpenCLIP ViT-B/32 with a recorded checkpoint, evaluation transform and fixed prompt set. Require B by d image features, C by d class features and B by C scores for C=10 and 100. Test unit norms, class permutation with corresponding label remap, singleton versus batch and a short final batch. Count each test item once.

**Resources.** [openclip](https://github.com/mlfoundations/open_clip/blob/v2.32.0/README.md#usage) lines 58-74 for model, tokenizer and evaluation mode. [Vision CIFAR](https://github.com/pytorch/vision/blob/v0.22.0/torchvision/datasets/cifar.py#L95-L125) lines 95-125 and 146 onward for metadata and targets.

**Figures.** Draw an unfilled audit table for class ID, name, prompt and score column.

**Boundaries.** Use zero-shot and metrics. Hints ask for one label inspection, then transform provenance, then a permutation test. Alphabetical prompt order need not match metadata.

### data

**Core.** Training consumes pairs while evaluation needs every valid match. An image identity that survives caption expansion lets the same annotations support both uses without leaking images across splits.

**Form.** Heavy. Give a Dataset contract, miniature fixtures and graded hints.

**Math.** Require image tensor C by H by W, caption string and stable image ID per pair. For m_i captions on image i expect sum_i m_i examples and one gallery entry per distinct image. Test shuffled annotations, repeated text on different images, unequal counts, missing files and disjoint split IDs. Specify a failure policy.

**Resources.** [cocoapi](https://github.com/cocodataset/cocoapi/blob/master/PythonAPI/pycocotools/coco.py#L90-L116) createIndex for image_id. [Vision Flickr30k](https://github.com/pytorch/vision/blob/v0.22.0/torchvision/datasets/flickr.py#L116-L175) lines 116-175 for the token-file convention. SCAN p. 9 sec. 4.1 for evaluation splits.

**Figures.** Draw an input fixture with two image IDs and blank relevance cells for the reader.

**Boundaries.** Recall noise and metrics. Hints ask which field identifies an image, which counts must agree and what survives shuffling. A caption index is unsafe as an image ID.

### Batch 4. A reproducible comparison

Finish this batch with redundancy at the start of Part 5.

### repository

**Core.** A loss class alone cannot tell you which gradients the launch script uses. Trace one automatic run through the parser, frozen teacher, candidate gathering and optimiser to identify the objective the student actually sees.

**Form.** Heavy. Give a flag-to-line table and trace one update before and after pruning.

**Math.** With G workers and B local pairs form B by GB logits per direction. Weight each soft CE by w alpha/2 and the mean hard loss by w(1-alpha). Here w=alpha=1, both scales are 50, teacher gradients stop and there is no T squared. Track the separate sparsity term. Eq. 1 sums directions, so its relative scale differs.

**Resources.** Repo script/auto_weight_inherit_100to75.sh lines 1-35 for synthetic input, gathering and scale. Under src/training use params.py 399-429 for defaults, main.py 225-236 for freezing, train.py 173-195, 333-384, 408-409 and 527-530 for mixing, pruning and scale resets. Under src/open_clip use clip_soft_loss.py 29-43 and 70-88 for targets. Tiny p. 5 sec. 4.1 for tau=1/50.

**Figures.** Draw local anchor rows against two workers' keys and mark the detached branch.

**Boundaries.** Preview affinity and learned-masks. The example launch uses synthetic data and 8 x 1024 candidates across devices. Tiny-supp p. 1 Table 8 reports 32,768 for LAION. A parser default alone cannot establish an active loss.

### experiment

**Core.** A laptop run can test whether soft targets help a fixed student. Keep the physical candidate pool identical across arms and measure peak memory before choosing the batch, since accumulation changes the update without enlarging that pool.

**Form.** Heavy. Give a two-arm protocol, byte ledger and fallback order for the 6 GB laptop and a T4.

**Math.** Count FP32 student weights, gradients and two AdamW moments as 16P bytes for P trainable scalars. Add frozen teacher storage by dtype, saved activations, B squared scores per live matrix and workspace. Measure a full warmed update including optimiser state. Reduce B in both arms if needed. With k equal microbatches average gradients over kB examples but retain B candidates. Compare hard CE with affinity at scale 50 using the same initial weights, crops, split, order, steps and paired seeds.

**Resources.** Mixed pp. 2-3 sec. 3.1 for master-weight alternatives. Tiny p. 7 Table 2 for the intervention. Repo train.py under src/training lines 173-195 for the mixture.

**Figures.** Draw a memory worksheet with explicit unknowns and a B by B grid repeated k times.

**Boundaries.** Recap AdamW moments, decoupled decay, activation recomputation and the bandwidth limit. Freeze the teacher in both arms and report extra teacher time. Never promise a batch fits from parameter counts.

### results

**Core.** A smaller model can improve retrieval yet lose classification accuracy or cost more to train. Pair runs by seed and compare the quality changes against measured resources before choosing a checkpoint.

**Form.** Light. Supply an empty results sheet and a clearly synthetic arithmetic example.

**Math.** Record split, gallery, prompts, top-1, both R@1 and R@5 directions, peak allocated bytes, examples per second and total training time. For n paired runs compute differences d_i, mean and sample SD with denominator n-1 for n>1. Show each difference. Compare warmed inference latency at fixed hardware, dtype and batch separately.

**Resources.** Tiny p. 6 Table 1 for separate tower counts, compute and accuracy, p. 8 Fig. 6 for training cost. Clipkd p. 6 Table 3 for retrieval columns.

**Figures.** Draw a blank quality versus latency plot with preferred corner marked and attach run IDs to the example.

**Boundaries.** Use metrics and experiment. One seed gives no estimate of seed variation. Keep paper values, illustrative numbers and local measurements separate.

### Part 5. Model compression

**Batch 4 concludes with this chapter.**

### redundancy

**Core.** A block can spend most of its weights in the MLP and most of its long-sequence arithmetic in attention. Count both before picking a dimension to shrink.

**Form.** Light. Work a per-block ledger and a crossover.

**Math.** For ordinary full multi-head attention of total width d and two-layer MLP width f, ignore norms and biases. Count 4d^2+2df weights. Multiply by BN for projection MACs, then add 2BN^2d for dense score and value products. At f=4d the latter equal all projections at N=6d. Include embeddings separately when comparing towers.

**Resources.** [attention](https://arxiv.org/pdf/1706.03762) pp. 4-5 secs. 3.2.2 and 3.3 Eq. 2 for map dimensions. Tiny p. 6 Table 1 for tower accounting.

**Figures.** Plot MACs by operation against N at d=512, f=2048.

**Boundaries.** Recall block. Structured handles slicing. Parameter share measures cost, never dispensability.

### Batch 5. What can a teacher transmit?

### soft-labels

**Core.** A correct top class hides how the teacher ranks plausible alternatives. Raising the temperature makes those differences easier to inspect, and matching the whole distribution gives supervision on every class.

**Form.** Light. Compare two teachers with the same winner.

**Math.** Define teacher p=softmax(v/T) and student q=softmax(z/T) over aligned classes for T>0. Derive log(p_i/p_j)=(v_i-v_j)/T. Expand H(p,q) as H(p)+KL(p||q) with p fixed. Mix with hard CE at unit temperature and distinguish the limits of ties and a unique maximum.

**Resources.** [hinton](https://arxiv.org/pdf/1503.02531) p. 2 sec. 2 Eq. 1 for temperature and pp. 2-3 for combined targets.

**Figures.** Plot two wrong-class probabilities for logits (5,2,0) versus (5,0,2) at T=1 and 4.

**Boundaries.** Recall entropy as mean surprise. Leave gradient size to t-squared. Confident wrong teachers also transfer errors.

### t-squared

**Core.** Softening both distributions reduces their difference and also shrinks the derivative through the logits. A factor T squared keeps the leading soft gradient comparable to the hard gradient as T rises.

**Form.** Light. Derive the limit and test the rate numerically.

**Math.** Expand the log normaliser in CE and differentiate with teacher fixed to get (q_i-p_i)/T. Centre v and z separately. For fixed C classes and T much larger than both maximum absolute centred logits, expand exp(z_i/T) to obtain q_i=1/C+z_i/(CT)+O(T^-2). Subtract to get (z_i-v_i)/(CT^2)+O(T^-3). Integrate the leading gradient to identify centred squared error up to a constant.

**Resources.** Hinton pp. 2-3 secs. 2 and 2.1 Eqs. 2-4 for the chain rule and limiting loss.

**Figures.** Tabulate raw and scaled norms at T=1,2,8,32 for v=(2,0,-2), z=(1,-1,0).

**Boundaries.** Recall chain rule and KL direction. Affinity uses a fixed inverse scale. The compensation is asymptotic.

### families

**Core.** Two students can agree on predictions while representing inputs in different coordinates. Choose the object to match by asking which transformations the student should be free to make.

**Form.** Light. Apply three tests to one rotated representation.

**Math.** For B examples compare class KL, squared feature residual after a width adapter and squared Gram residual on HH^T. For orthogonal R prove HR preserves the Gram matrix, generally changes raw features and preserves logits with a compensating R^T on the head. State which tests require paired rows or aligned classes.

**Resources.** [survey](https://arxiv.org/pdf/2006.05525) pp. 4-7 Fig. 3 and secs. 2.1-2.3 for the taxonomy. FitNets p. 3 Eq. 3 and RKD p. 3 Eq. 5 for concrete targets.

**Figures.** Draw the same triangle before and after a quarter turn with one corresponding coordinate highlighted.

**Boundaries.** Recall soft-labels. Leave adapters to fitnets and geometry to relational. Teacher update schedules form a separate choice.

### fitnets

**Core.** A narrow hidden layer cannot subtract a wide teacher tensor directly. A learned regressor makes their shapes compatible and gives early student layers a training signal before end-to-end distillation.

**Form.** Heavy. Trace two training phases and one adapter gradient.

**Math.** For aligned spatial sites stack student features S of width s and fixed hints H of width t. For a linear adapter A of shape s by t derive dL/dS=(SA-H)A^T for half squared Frobenius loss. Fit the guided prefix and regressor first, then train the full student with task and teacher outputs. For differing resolutions specify receptive-field alignment.

**Resources.** [fitnets](https://arxiv.org/pdf/1412.6550) pp. 3-4 secs. 2.2-2.3 Eqs. 2-3 and Algorithm 1 for hints and the handoff.

**Figures.** Draw two training passes with the frozen suffix and disposable adapter labelled.

**Boundaries.** Recall MLP composition. Transfer drops channel identities. Equal tensor sizes alone do not align spatial sites.

### transfer

**Core.** A student with different channels can still respond in the same places. Pooling channel energy and normalising the resulting map makes spatial emphasis comparable across networks.

**Form.** Light. Derive invariances and one failure case.

**Math.** For C by H by W activations sum squared values over channels at each site. Flatten, divide by the nonzero Euclidean norm and compare maps by Euclidean distance on a common grid. Prove invariance to channel permutation and global nonzero scaling. Specify how to handle zero maps.

**Resources.** [transfer](https://arxiv.org/pdf/1612.03928) pp. 3-5 sec. 3.1 Eqs. 1-2 for activation maps and normalised matching.

**Figures.** Draw two 2 by 2 channels and the pooled map before and after a swap.

**Boundaries.** Recall fitnets. Keep input-gradient transfer outside this example. These maps are distinct from transformer attention weights.

### Batch 6. Relations, targets and views

### relational

**Core.** Different widths rule out direct coordinate comparisons. A batch still gives corresponding pairs and triples whose relative geometry the student can reproduce.

**Form.** Heavy. Compare distance and angle losses on a rotated triangle.

**Math.** Divide each pair distance by the network's mean over distinct pairs, assumed positive. For triples take the dot product of unit displacements from the middle example, excluding zero edges. Compare teacher and student statistics with Huber loss. Prove invariance to translation, orthogonal maps and positive uniform scale. Count quadratic pairs and cubic triples.

**Resources.** [rkd](https://arxiv.org/pdf/1904.05068) pp. 3-4 secs. 3.2.1-3.2.2 Eqs. 5-10 for normalisers and penalties.

**Figures.** Draw two similar triangles and a shear with one changed angle.

**Boundaries.** Use families. Do not share a distance denominator across networks or assume a collapsed batch defines an angle.

### crd

**Core.** Teacher and student coordinates may differ even when they identify the same input. A classifier trained to distinguish paired features from independently drawn ones supplies a signal without prescribing a common basis.

**Form.** Heavy. Derive the binary critic and trace a negative bank.

**Math.** Let P be the joint feature law and Q the product of marginals. With K negatives per positive maximise E_P log h + K E_Q log(1-h). Differentiate pointwise to get h=P/(P+KQ) where defined. Show how a projected similarity parameterises the critic and why cached negatives approximate Q.

**Resources.** [crd](https://arxiv.org/pdf/1910.10699) pp. 3-4 sec. 3.1 Eqs. 4-7, 10 and 18-19 for class priors, objective and critic, p. 6 Table 1 for evaluation.

**Figures.** Plot optimal h against P/Q for K=1 and 16.

**Boundaries.** Contrast infonce's single index with this binary task. CLIP-KD uses CRD for a different distribution loss.

### decoupled

**Core.** The teacher can be most confident on examples where its ranking of wrong classes is useful. Ordinary KL downweights precisely that ranking as target confidence rises. Separating two terms makes the weighting explicit.

**Form.** Light. Derive the partition on three classes.

**Math.** Let p,q denote teacher and student, t the label. Factor each non-target mass as (1-p_t) times its conditional probability, likewise for q. Expand forward KL into binary KL on t versus rest plus (1-p_t) times conditional KL. Assume positive residual masses. Replace coefficients by alpha and beta to define DKD.

**Resources.** [dkd](https://arxiv.org/pdf/2203.08679) p. 3 sec. 3.1 Eqs. 1-6 for the identity, p. 5 Eq. 7 and Algorithm 1 for the new objective.

**Figures.** Hold conditional odds fixed while p_t rises from .5 to .99 and plot both coefficients.

**Boundaries.** Recall soft-labels. Renormalise the wrong classes. Independent weights generally change the objective.

### deit

**Core.** The label and teacher may disagree on an image. Separate learned tokens give each target its own readout while gradients from both shape the shared transformer.

**Form.** Heavy. Follow one disagreement through training and evaluation.

**Math.** Append class and distillation tokens to N patches. Use half the sum of CE on the class head against y and CE on the second against the frozen teacher argmax. Trace which parameters receive both gradients. For the paper's late fusion add the two softmax outputs before argmax.

**Resources.** [deit](https://arxiv.org/pdf/2012.12877) pp. 6-8 sec. 4 Eqs. 2-3 and Fig. 2 for hard versus soft targets and token placement, p. 10 for head comparison.

**Figures.** Draw two labelled output paths through one shared block with conflicting target indices.

**Boundaries.** Use vit. Distinguish the single-head hard objective from the two-token variant. A hard teacher label carries no runner-up probabilities.

### patient

**Core.** A crop may remove the object that made the teacher confident. Matching the teacher on the exact transformed input removes a source of target disagreement, and a longer run exposes more such inputs.

**Form.** Light. Compare fixed, independent and shared views with training length held fixed.

**Math.** For view a minimise expected CE between p_T(a(x)) and q_S(a(x)). With independent teacher view b, condition on the student's view and use linearity in the target to obtain the conditional mean teacher prediction. For mixup share both indices and coefficient. Vary duration separately.

**Resources.** [patient](https://arxiv.org/pdf/2106.05237) pp. 4-6 secs. 3.1.1-3.3 for consistency, mixup and schedules, p. 7 Table 1 for resolution controls.

**Figures.** Draw a two-object scene with disjoint crops and mark which target accompanies each.

**Boundaries.** Recall augmentation as sampling a transformation. Unlike DINO the goal is same-input imitation. Shared source image alone is insufficient.

### dino

**Core.** Without labels a teacher can come from earlier student weights. Asking local views to predict a global view encourages agreement across crops, but a constant predictor can also agree. Inspect how centring and sharpening change that failure mode.

**Form.** Heavy. Trace one multi-crop step and diagnose two collapsed outputs.

**Math.** For teacher logits v subtract running centre c before softmax at T_t. Compare detached global targets with student softmax at T_s on every different view. With two global and L local crops average 2(L+1) terms. Update teacher by EMA of student weights and centre by EMA of mean raw teacher logits. Compare uniform and single-class collapse via entropy.

**Resources.** [dino](https://arxiv.org/pdf/2104.14294) pp. 3-4 sec. 3 Eqs. 1-4 and Algorithm 1 for updates, p. 9 sec. 5.3 Eq. 5 for the entropy diagnostic.

**Figures.** Draw the allowed edges for two global and two local views, with teacher gradients stopped.

**Boundaries.** Recall MoCo's moving encoder. There is no negative queue here. The stabilisers give empirical protection, not a proof against collapse.

### Batch 7. Who chooses the next prefix?

### sequence-kd

**Core.** A translation teacher assigns probability to many acceptable strings. Replacing that distribution with one complete teacher translation turns distillation into ordinary supervised training and discards the other modes.

**Form.** Heavy. Work a two-step tree and compare greedy and beam outputs.

**Math.** Factor q(y|x) over tokens through EOS. Expand expected sequence negative log likelihood under teacher p into conditional cross-entropies weighted by teacher prefix probabilities. Replace p by a point mass on a beam candidate to recover token NLL on that string. Contrast word KD on reference prefixes.

**Resources.** [seqkd](https://arxiv.org/pdf/1606.07947) pp. 3-4 secs. 3.1-3.2 Eq. 3 for the approximation, p. 7 Table 1 for decoding comparisons.

**Figures.** Draw a tree where the most likely first word misses the best complete string.

**Boundaries.** Recall GPT and decoding. Beam search need not find the mode. Keep prefix mismatch for on-policy.

### reverse-kl

**Core.** With limited capacity a student may have to choose between missing teacher mass and putting mass where the teacher assigns almost none. Reversing KL changes which error dominates.

**Form.** Light. Evaluate two restricted candidates on three outcomes.

**Math.** Write forward KL as E_p log(p/q) and reverse as E_q log(q/p), with p the teacher. Compare p=(.49,.02,.49) with q=(.33,.34,.33) and (.97,.02,.01). Show the support condition for each finite divergence and the common optimum if q can equal p. Reverse KL includes student entropy.

**Resources.** [gkd](https://arxiv.org/pdf/2306.13649) p. 3 sec. 2 before Eq. 1 and pp. 4-5 choice of divergence for orientation and capacity limits.

**Figures.** Tabulate per-outcome contributions and totals for both candidates.

**Boundaries.** Recall KL as excess expected log loss. Keep prefixes fixed. Mode seeking is a tendency under constraints, not a universal theorem.

### on-policy

**Core.** A student visits prefixes missing from the reference set as soon as it makes a different choice. Querying the teacher at those prefixes trains recovery where the student needs it.

**Form.** Heavy. Trace one off-reference branch and the update that follows.

**Math.** Draw a complete trajectory from the current student with probability lambda, otherwise use data. Average per-token divergences between teacher and student on those prefixes over valid positions with aligned vocabularies. Treat sampled tokens as fixed during the update. Show the two endpoints and identify the omitted derivative through the sampling law.

**Resources.** GKD pp. 3-4 sec. 3.1 Eqs. 2-4 and Algorithm 1 for the mixture and stop-gradient treatment.

**Figures.** Overlay visited nodes on the sequence-kd tree and mark teacher queries after divergence.

**Boundaries.** Separate reverse-kl's choice of divergence from prefix sampling. The teacher still supplies distributions even on student rollouts.

### traces

**Core.** An answer gives no direct supervision for intermediate choices. A worked rationale adds targets, but fluent wrong steps can become training labels too. Test whether the benefit survives without a supplied rationale at inference.

**Form.** Light. Compare answer-only, auxiliary and concatenated targets.

**Math.** Write the auxiliary objective as label NLL plus lambda times rationale NLL with distinct task prompts. Contrast joint generation p(r|x)p(y|x,r). Count supervised tokens and hold the evaluation input fixed. Audit correct answers with invalid steps separately.

**Resources.** [traces](https://arxiv.org/pdf/2305.02301) p. 4 sec. 3.2 Eqs. 1-4 for training targets, p. 9 Eq. 5 and Table 2 for the concatenated control.

**Figures.** Draw the two conditional graphs and mark which tokens must be decoded at test time.

**Boundaries.** Recall sequence-kd. Chain-of-thought covers prompting. Imitating a rationale cannot establish that it caused the teacher's answer.

### Batch 8. Removing weights

### magnitude

**Core.** Zeroing a small weight makes a small parameter change. That need not mean a small loss change, so test accuracy both immediately after pruning and after retraining the survivors.

**Form.** Light. Work a threshold and a rescaling counterexample.

**Math.** Choose a fixed retained count by absolute value with deterministic ties. For a twice differentiable loss expand the single-coordinate change as -g_i w_i + H_ii w_i^2/2 plus remainder. Near stationarity comparable curvatures motivate the ranking. Rescale adjacent bias-free ReLU layers by c and 1/c for c>0 to change ranks at fixed function.

**Resources.** [han](https://arxiv.org/pdf/1506.02626) p. 3 sec. 3 Fig. 2 for train, prune and retrain, pp. 4-5 Tables 1-2 for retained counts. Derive the local argument independently.

**Figures.** Draw before, masked and refitted scalar paths with the same output scale.

**Boundaries.** Use redundancy and recall a second derivative as local curvature. Irregular zeros alone leave dense shapes unchanged.

### structured

**Core.** Removing a whole hidden unit deletes both the map into it and its contribution to the next layer. Coupled slices reduce dense arithmetic while preserving the residual width.

**Form.** Heavy. Trace one head and one FFN channel through compact matrices.

**Math.** For row inputs remove a column of W1, matching bias and row of W2 to save 2d weights plus bias. For a head of width d_h delete its Q,K,V output columns and output-projection input rows, saving 4d d_h weights. Hold d fixed. Verify equality to zeroing the corresponding branch before mixing with dropout off.

**Resources.** [prunedheads](https://arxiv.org/pdf/1905.10650) pp. 2-3 Eq. 1 and sec. 2.3 for ablation, p. 6 sec. 4.1 Eq. 2 for sensitivity. Repo src/open_clip/model.py 139-206 for compact slices.

**Figures.** Draw matched cut lines on four projections and label retained dimensions.

**Boundaries.** Recall heads. Learned-masks chooses units. Changing the head count while repartitioning the same width saves no projection weights.

### learned-masks

**Core.** A useful head depends on which other units survive. Train gates alongside weights under a size target, then convert the chosen structure into smaller dense matrices.

**Form.** Heavy. Derive one gate, count its shared costs and compare the paper with the implementation.

**Math.** For u uniform on (0,1) apply sigmoid to (logit(u)+a)/b with b>0. Stretch to [l,r] with l<0 and r>1, then clip to [0,1]. Solve the threshold for P(open)=sigmoid(a-b log(-l/r)). Sum expected active weights, multiplying probabilities only for independent gates. Define p as expected removed fraction and q as target. Compare the paper's linear and quadratic terms in p-q with the code's positive shortfall max(q-p,0).

**Resources.** [concrete](https://arxiv.org/pdf/1712.01312) pp. 4-6 Eqs. 10-12 and 16 for hard-concrete and groups. Tiny p. 4 Eqs. 4-8 for coupled masks. Repo src/open_clip/l0module.py 150-254 and src/training/train.py 260-283, 333-384 for pooled penalty and physical pruning.

**Figures.** Plot sampled gate against u and expected active count against a for l=-.1,r=1.1,b=2/3.

**Boundaries.** Recall backprop as differentiating the sampled path. Expected size need not equal the final deterministic mask count.

### lottery

**Core.** A successful sparse model may owe its performance to the surviving weights' original values. Reset the same mask to two different initialisations to isolate that dependence.

**Form.** Light. Design a paired reset control.

**Math.** Save initial weights w0. After each train and magnitude-prune round reset survivors to m times w0 elementwise and restart optimisation. Compare an independent draw under the identical mask and schedule. Pruning fraction p of survivors for r rounds leaves approximately (1-p)^r, up to rounding. Track steps to a fixed validation target and held-out accuracy.

**Resources.** [lottery](https://arxiv.org/pdf/1803.03635) p. 2 sec. 1 numbered procedure and Fig. 1, p. 4 sec. 2 Fig. 3 and random reinitialisation paragraph for controls.

**Figures.** Draw the fork after mask discovery with shared mask and distinct seeds.

**Boundaries.** Recall initialisation as a random draw. Unlike magnitude's fine-tuning, both arms discard trained values. Include the cost of finding the mask.

### Batch 9. Compressing two towers together

### affinity

**Core.** A smaller CLIP has no permanent class list to imitate. The teacher can instead tell it how each image ranks this batch's texts and vice versa. This transfers relative scores without requiring identical embedding coordinates.

**Form.** Heavy. Work a non-symmetric three-pair batch and differentiate one cell.

**Math.** For model m form S_m=50 U_m V_m^T with unit rows and identical pair order across models. Let P_m and R_m normalise rows and columns separately. Average H(P_t,P_s) and H(R_t,R_s) over anchors and directions. Derive the student logit gradient (P_s-P_t+R_s-R_t)/(2B). Multiply by 50 for cosine scores. At B=1 it vanishes.

**Resources.** Tiny p. 3 sec. 3.1 Eqs. 1-3 for the directional sum and p. 5 sec. 4.1 for tau. Repo src/open_clip/clip_soft_loss.py 70-88 and src/training/train.py 173-195 for averaging and the default soft-only branch.

**Figures.** Draw the same cell under row and column normalisation in both models.

**Boundaries.** Recall t-squared. At fixed tau=1/50 with no hard mixture there is no varying high-T balance to preserve. Adding a multiplier would still change the balance with mask penalties.

### inheritance

**Core.** A compatible teacher already contains trained filters and layers. Extracting a consistent subset gives the smaller student a starting function, while affinity supplies a way to repair what the cut changed.

**Form.** Heavy. Trace manual and learned selection through one residual block.

**Math.** For teacher depth D and student depth L<=D the released manual rule selects j floor(D/L) for 0<=j<L. Compute 12 to 6 and 12 to 9 explicitly. Keep leading image channels, slice Q,K,V separately and propagate width indices through residuals, norms and projections. Automatic selection gates heads, FFN neurons and shared embedding coordinates before compaction.

**Resources.** Tiny pp. 3-4 sec. 3.2 Fig. 3 for the uniform-layer description, p. 7 Tables 3-4 for controls. Repo src/open_clip/weight_inherit.py 54-61, 81-86 and 101-131 for manual indices, model.py 139-206 and 648-649 for automatic groups.

**Figures.** Draw the two depth selections and matching channel cuts on both sides of a skip.

**Boundaries.** Use structured and learned-masks. The first nine layers survive 12 to 9. A sliced model need not preserve the old outputs, especially when normalisation width changes.

### stages

**Core.** A severe cut changes many representations before any can recover. Training between cuts can reduce that disruption, but spending epochs on larger intermediates also changes cost.

**Form.** Heavy. Trace checkpoints and compare equal-epoch with equal-compute controls.

**Math.** Define retained fraction relative to the original prunable count. For 100,75,50,25 percent retained, compute successive removed fractions of the current model as 1/4,1/3,1/2. Separate the teacher supplying targets from the checkpoint supplying weights. Sum per-stage steps times measured step cost. Contrast 47.0 and 49.0 top-1 at two total epochs.

**Resources.** Tiny pp. 4-5 sec. 3.3, Algorithm 1 and sec. 4.1 for abrupt failure, LAION 6/16/16 epochs and YFCC 100% to 50% to 10% retained over two 25-epoch stages, p. 8 Table 6 for the ablation. Repo script/auto_weight_inherit_{100to75,75to50,50to25}.sh lines 8-36 for synthetic six-epoch examples and cumulative sparsity.

**Figures.** Draw retained size against epochs with mask learning and recovery distinguished.

**Boundaries.** Recall inheritance. The 25 points are a schedule choice. The released example commands do not reproduce the paper's data or epoch budget unchanged.

### clip-kd

**Core.** Feature matching wins a comparison in CLIP-KD while TinyCLIP emphasises affinity. The studies change the starting weights, data and objective together, so the reported rankings apply to their own training recipes.

**Form.** Heavy. Reconstruct a results table and design a crossed loss-by-initialisation experiment.

**Math.** Expand teacher-to-student KL as soft CE minus fixed teacher entropy. Contrast bidirectional distribution matching with squared error on aligned unit features, equal to twice one minus cosine per vector. CLIP-KD retains hard CLIP. For ViT-T/16 ImageNet zero-shot compare baseline 30.6%, CRD 31.9%, FD 34.2% and FD+ICL+CRD 34.9%. Compute within-table gains only.

**Resources.** Clipkd pp. 3-5 Eqs. 4-11, 14-16 and 18 for objectives, p. 5 Table 1 for numbers, p. 8 Table 5 and p. 13 Tables 6-7 for model and weight controls. Tiny p. 7 Table 2 for its distinct single-modality comparator.

**Figures.** Plot the four scores on one axis and draw a blank two-by-two study with random or inherited initialisation.

**Boundaries.** Recall fitnets and affinity. Hold data, student size, teacher, candidate pool, hard weight, tuning budget and seeds fixed. Inheritance, data and capacity are hypotheses. CRD here differs from the binary critic.

### mobileclip

**Core.** Repeated teacher inference can dominate student training. Storing caption variants and teacher features with reproducible views moves that work offline, at the cost of storage and a finite set of views.

**Form.** Heavy. Trace cache construction, replay and a break-even calculation.

**Math.** Store transform parameters and corresponding teacher embeddings per image variant plus caption embeddings. Rebuild batch similarities after sampling. Write (1-lambda)L_clip+lambda L_distill. If preprocessing costs C and repeated runs cost A online or R cached in the same units, savings require n(A-R)>C and A>R. Count feature bytes by variant, dimension and dtype.

**Resources.** [mobileclip](https://arxiv.org/pdf/2311.17049) p. 3 sec. 3.1 Eqs. 1-2 for replay and mixture, p. 6 Tables 2-3 for training and loss ablations.

**Figures.** Draw two shuffled batches reusing one cached image view but yielding different target rows.

**Boundaries.** Recall patient and affinity. Cache embeddings, since row probabilities depend on other candidates. Replaying an unrelated crop breaks correspondence.

### Batch 10. Representing weights and updates

### formats

**Core.** A bit budget must cover both the largest magnitude and the smallest useful increment. Floating point varies the spacing with magnitude, so a representable update can disappear when added to a larger weight.

**Form.** Light. Derive the grid and round one update.

**Math.** For normal binary numbers write sign times 2^e times (1+k/2^f), integer 0<=k<2^f. Spacing in [2^e,2^(e+1)) is 2^(e-f). For FP16 f=10 and normal e=-14 through 15, derive maximum 65504 and minimum positive subnormal 2^-24 with gradual underflow. Round 1+2^-12 to nearest and compare with accumulating in FP32.

**Resources.** Mixed pp. 2-3 secs. 3.1-3.2 for lost updates and exponent range. [quant](https://arxiv.org/pdf/1712.05877) p. 3 Eq. 1 for the constant-step integer contrast.

**Figures.** Draw adjacent grids immediately below and above 1 with the proposed update.

**Boundaries.** Precision covers compute and storage choices. PTQ chooses a grid. Subnormal spacing stays constant and hardware may flush those values.

### ptq

**Core.** A single outlier can consume most of an integer grid. Calibration lets a frozen model trade clipping a tail against rounding the bulk more accurately.

**Form.** Heavy. Sweep clipping thresholds and inspect a held-out layer output.

**Math.** For b bits, s>0 and representable integer zero point z, clamp round(x/s)+z to [0,2^b-1] and reconstruct s(q-z). Bound in-range absolute error by s/2. For a symmetric signed grid with endpoints +/-Q set s=A/Q, then split empirical MSE by |x|<=A versus tails. Choose A on calibration data and compare per-tensor and per-channel choices.

**Resources.** [ptq](https://arxiv.org/pdf/2106.08295) p. 4 sec. 2.2 Eqs. 4-7 for the grid and pp. 9-10 sec. 3.1 Tables 1-2 for range selection. Quant p. 3 Eqs. 3-5 for rescaling products.

**Figures.** Plot the two error contributions on 100 values spaced across [-1,1] plus one 8 for Q=7.

**Boundaries.** Recall formats. Keep training for qat. The minimum tensor MSE need not maximise validation accuracy.

### qat

**Core.** Rounding changes a network's forward predictions but has zero derivative almost everywhere. A surrogate backward pass lets floating weights adapt to the grid they will use at inference.

**Form.** Heavy. Trace a weight across a rounding boundary and specify an export check.

**Math.** Use PTQ's quantise-dequantise map for weights and activations in the forward pass. Substitute derivative one inside the fixed representable interval and zero outside, declaring the endpoint convention. Update latent real weights. Show how several sub-step updates can cross one bin and compare exported operator outputs with fake quantisation.

**Resources.** Quant pp. 5-6 sec. 3 Eqs. 12-14 for simulation and batch norm folding. PTQ pp. 19-20 sec. 4.1 Eqs. 36-37 for the straight-through estimator.

**Figures.** Draw the staircase, surrogate derivative and latent iterates on aligned axes.

**Boundaries.** Recall backprop. The surrogate is biased. Fake quantisation alone gives no integer-kernel speed measurement.

### lora

**Core.** Fine-tuning a dense layer normally allocates gradients and optimiser state for every entry. Restricting the update to a low-rank product leaves the base frozen and allows the final update to merge into it.

**Form.** Heavy. Derive both gradients, count state and check merged predictions.

**Math.** In column notation let W be m by n, A be r by n and B be m by r. Set W_eff=W+cBA with c=alpha/r. Rank of the change is at most r. For G=dL/dW_eff derive cB^T G and cG A^T for A and B. With A random and B zero only B can move on the first loss gradient. Compare r(m+n) with mn and merge for fixed adapters at evaluation.

**Resources.** [lora](https://arxiv.org/pdf/2106.09685) p. 4 sec. 4.1 Eq. 3 and the initialisation and inference paragraphs on pp. 4-5 for factors, scaling and merge.

**Figures.** Draw the frozen map and parallel rank-r path with counts for m=n=512,r=8.

**Boundaries.** Recall low-rank factorisation and the chain rule. B names a factor locally. The base matrix can remain full rank and still occupies memory.

## Other chapters

One line of scope for each chapter that has no entry.

## Part 0. Mathematics

- `shapes` Track singleton reuse across examples. Matmul supplies the contraction rule.
- `dot` Separate length from alignment. Leave the closest-point argument to projections.
- `matmul` Trace input and output axes through a bank of dot products. CLIP chooses the retrieval orientation.
- `projections` Find the nearest point on a line by orthogonality. Extend to several columns in least-squares.
- `least-squares` Project onto the column space and address nonunique coefficients. Linear interprets the residuals.
- `eigenvectors` Identify invariant directions of square maps. SVD handles rectangular maps.
- `svd` Track input and output axes and stretch factors. Leave truncation to low-rank.
- `low-rank` Trade discarded directions for storage. LoRA restricts an update instead of approximating the base.
- `gradients` Connect directional slopes to steepest ascent. Chain composes derivatives.
- `chain` Propagate a perturbation through Jacobians. Backprop accumulates sensitivities in reverse.
- `curvature` Compare directional bending and conditioning. Momentum treats oscillating iterates.
- `random-variables` (packed). Define a random variable as a map from outcomes to values and derive its law from preimages. Use mass, density and the cumulative distribution function to describe that law. A ReLU of a uniform input on [-1, 1] gives a worked example with both an atom and a density. Leave expectation and sampling to their own chapters.
- `expectation` (packed). Define expectation as an integral against the law and give the conditions for linearity. Use a two-pair TinyCLIP batch to show how conditioning groups outcomes and why averaging a probability before taking its log changes the expected loss. Leave Monte Carlo estimation and its error to `monte-carlo`.
- `variance` (packed). Define variance as a second central moment and identify the covariance terms in a sample mean. Use total variance to distinguish within-group spread from variation between conditional means. The TinyCLIP toy batch illustrates why shared negatives can invalidate the independent-row calculation. Leave the SGD noise-floor proof to `sgd`.
- `gaussians` Describe normal laws by means and covariances. GDA fits them per class.
- `bayes` Update priors using likelihood and evidence. Naive-bayes factors the likelihood.
- `sampling` (packed). Start with inverse transform sampling. Compare ordered index draws with and without replacement, then use an image-caption batch to show how identical per-position distributions can yield different batch laws. Distinguish the sampling rule from changes due to dataset construction. Leave sampled-gradient estimators to `sgd`.
- `monte-carlo` (packed, short page). Estimate an expectation with a sample mean and explain when the standard error decays as the inverse square root of the number of draws. Use independent TinyCLIP toy batches to show why estimating uncertainty over dependent rows undercovers. Leave the gradient estimators to `policy-gradients` and `sgd`.
- `entropy` (packed). Derive expected self-information, its uniform maximum, and conditional entropy. Use the TinyCLIP toy batch to distinguish an average reduction in entropy from a reduction in every condition. Leave forecast scoring and model projection to `cross-entropy`.
- `cross-entropy` Score predictions under a target law. KL isolates the excess cost.
- `kl` Derive the directed excess and support condition. Reverse-kl compares constrained fits.
- `mle` Turn independent likelihood factors into summed log scores. Priors-map adds prior information.
- `priors-map` Derive a posterior mode and link a Gaussian prior to ridge. Keep posterior uncertainty separate.
- `statistical-bias-variance` Decompose estimator error across samples. Part 1 adds prediction noise.
- `sgd` Compare full and sampled gradient steps. Accumulation combines microbatches.
- `momentum` Track a running direction through a narrow valley. Adam adds coordinate scales.
- `adam` Trace moment estimates and early bias correction. AdamW changes shrinkage.
- `adamw` Separate decay from adaptive rescaling. Ridge supplies the ordinary gradient comparison.
- `warmup` Describe the initial learning-rate ramp. Decay covers the later schedule.
- `decay` Compare late step sizes after warmup. Keep learning-rate decay distinct from AdamW weight decay.

## Part 1. Classical ML

- `recipe` Connect a prediction rule to data and loss. Generalisation asks how to test it.
- `linear` Fit a line and inspect residuals. Least-squares supplies the geometry.
- `ridge` Stabilise correlated predictors with a quadratic penalty. Compare lasso at zero.
- `lasso` Show when an absolute penalty removes a coefficient. Magnitude removes weights after fitting.
- `logistic` Map a linear score to binary probability. SigLIP changes the example to a pair.
- `softmax` Compare competing class rows and their gradients. InfoNCE supplies temporary classes.
- `discriminative-generative` Contrast direct conditional prediction with joint modelling. GDA supplies a fitted example.
- `naive-bayes` Add word evidence under conditional independence. Address unseen words before comparing logistic scores.
- `gda` Derive class boundaries from Gaussian densities. Contrast shared and separate covariance assumptions.
- `svm` Locate the points limiting a margin. Triplet uses relative distances instead.
- `kernels` Replace explicit feature expansion with pair comparisons. Kernel-regression uses similarities as weights.
- `kernel-regression` Average local observations around a query. Attention learns the lookup.
- `nearest-neighbours` Vary neighbourhood size at fixed distance. Metric-learning changes the distance.
- `metric-learning` Diagnose irrelevant similarity cues. Triplet specifies one ordering objective.
- `k-means` Alternate assignments and centres. EM softens assignments under a probability model.
- `em` Alternate responsibilities and parameter fits. Keep latent likelihood distinct from k-means distortion. Build the Gaussian mixture from its generative assumptions, one at a time, as the owner's notes do.
- `pca` Maximise projected variance after centring. SVD supplies the computation.
- `trees` Score local splits by error reduction. Boosting combines successive trees.
- `boosting` Fit residual corrections. Connect squared loss to gradients beyond regression.
- `generalisation` Quantify held-out uncertainty and leakage. Evaluation extends the protocol to language models.
- `bias-variance-tradeoff` Explain test error across repeated training sets. Double-descent tests the usual curve.
- `double-descent` Examine interpolation with growing feature count. Distinguish the simulation from a universal law.

## Part 2. Deep networks

- `mlp` Compose affine maps and nonlinearities. Transformer-mlp shares one such map across positions.
- `backprop` Accumulate gradients through shared paths. Chain supplies local derivatives.
- `activations` Compare saturation and active regions. Initialisation controls starting input scales.
- `initialisation` Track signal variance with depth. Lottery tests specific starting values after pruning.
- `convolution` Derive local weight sharing and output shape. LeNet assembles layers.
- `lenet` Trace early recognition through convolution and subsampling. AlexNet changes training scale.
- `alexnet` Connect GPU training, nonlinearities and image classification. Algorithmic-progress holds accuracy fixed.
- `vgg` Compare stacked small filters by receptive field and count. Inception uses parallel scales.
- `inception` Follow parallel branches and bottlenecks. Contrast VGG's sequential stack.
- `residual` Track identity and learned paths through addition. Block places normalisation around them.
- `batchnorm` Separate batch statistics from running estimates. Layernorm changes the axes.
- `layernorm` Normalise one example's feature row. RMSNorm drops centring.
- `regularisation` Connect training constraints to held-out error. Augmentation changes the data distribution.
- `augmentation` Name transformations that preserve a target and cases that break it. SimCLR uses them to define pairs.
- `word2vec` Learn word vectors by context prediction. Embeddings covers lookup mechanics.
- `rnn` Unroll recurrent state and repeated derivatives. LSTM adds gated memory.
- `lstm` Follow cell retention and updates. Seq2seq uses states across two networks.
- `seq2seq` Trace the fixed encoder summary into generation. Bahdanau-attention relaxes that bottleneck.
- `bahdanau-attention` Align decoder steps with encoder states. Attention generalises the scoring rule.
- `autoencoders` Relate reconstruction to bottleneck capacity. VAE imposes a latent distribution.
- `vae` Separate reconstruction and prior matching. Recall KL and explain stochastic latent sampling.
- `gan` Distinguish generator and discriminator objectives. Compare adversarial training with reconstruction.
- `diffusion` Relate successive corruption to learned denoising. Keep generation steps distinct from GAN training.

## Part 3. Attention and transformers

- `tokens` Count the sequence under different splits. Tokenisers owns the round trip.
- `embeddings` Turn token IDs into learned rows. Word2vec explains one training signal.
- `attention` Derive a weighted value lookup. Scaling controls score spread.
- `scaling` Derive variance under independence. Temperature concerns a different source of logit scale.
- `heads` Show why parallel lookups can select different features. Structured removes whole paths.
- `masks` Exclude forbidden keys before normalisation. GPT uses causal visibility.
- `positions` Expose permutation symmetry and add order information. RoPE changes the dot product.
- `transformer-mlp` Explain nonlinear feature mixing within a token. Attention mixes across tokens.
- `block` Trace a pre-LN residual stream. A0 tests its implementation.
- `vit` Turn patches into tokens and pool a class row. CLIP connects this tower to text.
- `bert` Score selected masked positions with bidirectional context. Contrast GPT's shifted targets.
- `gpt` Factor sequence probability into causal predictions. Decoding chooses a path.
- `tokenisers` Check reversibility and vocabulary costs. BPE learns merges.
- `bpe` Trace training counts and replay merge ranks. Keep normalisation in tokenisers.
- `decoding` Compare greedy and sequence choices on a tree. Decoder-sampling introduces randomness.
- `decoder-sampling` Track probability mass after truncation. Temperature also changes training gradients.
- `rope` Derive relative phase from query and key rotations. Long-context tests extrapolation.
- `rmsnorm` Test scale and shift behaviour against LayerNorm. Keep residual ordering in block.
- `swiglu` Trace multiplicative gates at a matched parameter budget. Compare transformer-mlp.
- `mqa` Share keys and values across query heads. KV-cache measures storage.
- `gqa` Count intermediate sharing groups between MQA and independent heads. MLA compresses differently.
- `mla` Factor the cached representation and reconstruct scores. Separate latent width from GQA groups.
- `sliding-window` Trace reachable positions across layers. Sparse-attention adds distant links.
- `sparse-attention` Compare local and strided routes. Distinguish permitted edges from FlashAttention tiling.
- `linear-attention` Reorder feature-map sums. State when this changes the softmax kernel.
- `state-space-models` Unroll a linear recurrence into a filter. Contrast input-dependent state updates.
- `hybrids` Account for cache and state by layer type. Keep quality claims separate from byte counts.
- `moe` Route tokens to selected feed-forward experts. Expert-parallel owns communication.

## Part 6. GPUs and memory

- `throughput` Distinguish work per second from single-request latency. Roofline adds resource ceilings.
- `cpu-gpu` Compare execution resources for independent work. SIMT explains GPU scheduling.
- `simt` Map threads to shared instructions. Warps handles divergent control flow.
- `warps` Trace active lanes through branches. Occupancy counts resident groups.
- `memory` Locate registers, shared storage, caches and device memory. Bandwidth prices transfers.
- `bandwidth` Count reads and writes across a named boundary. Intensity adds useful work.
- `arithmetic-intensity` Recount operations per byte after reuse. Roofline converts the ratio to a limit.
- `roofline` Find the crossover of compute and bandwidth ceilings. Profiling tests realised performance. The source pack has dedicated material for `throughput`, `cpu-gpu`, `simt` and `warps`. Keep warp-count estimates tied to their scheduling assumptions.
- `cuda-kernel` Map a launch index to an output and check tails. CUDA blocks group workers.
- `cuda-blocks` Distinguish grid coordinates and local cooperation. Shared-memory sets the reuse scope.
- `shared-memory` Stage a tile for cooperating threads. Synchronisation establishes safe reuse.
- `synchronisation` Trace read-after-write hazards and barrier participation. Apply to tiled products.
- `occupancy` Relate resident warps to latency hiding. A residency ceiling does not predict throughput alone.
- `coalescing` Count memory transactions for lane addresses. Tiled matmul chooses a load layout.
- `naive-matmul` Count repeated loads per output. Cache-tiled-matmul groups reuse.
- `cache-tiled-matmul` Size working sets for cache locality. GPU tiling adds explicit cooperation.
- `gpu-tiled-matmul` Derive traffic savings for shared tiles. Tensor-cores changes the inner operation.
- `tensor-cores` Trace matrix fragments and register traffic. Precision separates operand and accumulator formats.
- `precision` Compare short floating formats during training. Formats derives the representable grid.
- `loss-scaling` Protect gradient range and undo the scale before updates. Distinguish t-squared.
- `checkpointing` Trade saved activations for recomputation. Flashattention-backward uses the same idea per tile.
- `accumulation` Weight microbatch gradients by example count. Effective-batch tests coupled losses.
- `effective-batch` Count visible CLIP candidates separately from examples per update. Experiment fixes both.
- `attention-io` Count intermediate reads and writes per kernel. Attention-matrix isolates the largest object.
- `attention-matrix` Compare score storage with on-chip capacity. Attention-tiling avoids storing the square.
- `attention-tiling` Tile both products before restoring normalisation. Softmax-tiling-problem explains the obstacle.
- `softmax-tiling-problem` Exhibit inconsistent local denominators. Online-softmax reconciles them.
- `online-softmax` Rescale accumulated mass when the maximum changes. Flashattention carries weighted values too.
- `flashattention` Combine exact online normalisation and tiled products. Leave gradients to the backward chapter.
- `flashattention-backward` Recover probabilities from saved row statistics. Relate recomputation to checkpointing.
- `flashattention-2` Compare warp work partition and non-matrix cost. The next version overlaps operations.
- `flashattention-3` Schedule overlapping products and softmax. Separate hardware capabilities from the algorithm.
- `flashattention-later` Recalculate bottlenecks for newer hardware. Keep version-specific claims dated.
- `triton` Express a tiled program and fused reductions. Torch-compile starts with a graph.
- `torch-compile` Trace graph capture, fusion and breaks. Profiling checks the generated work.
- `profiling` Move from timeline to kernel counters. Compare a measured limit with roofline.
- `interconnects` Price transfers across different links. Collective operations combine those paths.
- `collectives` Trace ring reduction and gathering. Data-parallel supplies the gradient payload.
- `data-parallel` Average replica gradients and budget communication. ZeRO changes state ownership.
- `tensor-parallel` Split paired matrix products and locate reductions. Pipeline-parallel splits depth.
- `pipeline-parallel` Count idle slots under a microbatch schedule. Distinguish scheduling from accumulation.
- `expert-parallel` Dispatch and return routed tokens. MoE owns the selection rule.
- `zero` Partition optimiser state, gradients and parameters in stages. FSDP gives a concrete lifetime.
- `fsdp` Trace a layer's gather, release and reduction. Account for transient memory beyond ZeRO's steady state.

## Part 7. Scale and frontier models

- `pretraining-data` Track filtering, deduplication and usable tokens. Contamination targets evaluation overlap.
- `kaplan-scaling` Fit loss against resources. Chinchilla revisits allocation at fixed compute.
- `chinchilla` Trade parameters against tokens on an equal-compute curve. Keep deployment costs separate.
- `scaling-after-chinchilla` Add inference demand and limited data. Compare equal-loss alternatives.
- `emergence` Apply different graders to smooth improvement. Evaluation owns metric design.
- `training-compute` Reconcile token and hardware estimates. Roofline bounds feasible utilisation.
- `flops-dollar` Convert a specified bill into compute per dollar. Separate training cost from hardware price.
- `power` Integrate power over runtime. Training-compute alone cannot supply energy.
- `algorithmic-progress` Hold quality fixed while comparing resource needs. Distinguish hardware gains.
- `compute-milestones` Label the provenance of historical estimates. Separate measured and inferred budgets.
- `sft` Mask conversation targets for supervised updates. GPT supplies token likelihoods.
- `reward-models` Convert preference gaps into pair probabilities. RLHF uses the resulting score.
- `policy-gradients` Derive a reward-weighted score estimator. PPO constrains repeated updates.
- `ppo` Compare clipped and unclipped probability ratios. Keep reference-policy penalties separate.
- `rlhf` Connect demonstrations, preference fitting and policy updates. Inspect reward overoptimisation.
- `dpo` Derive paired log odds relative to a reference. Contrast the explicit RLHF reward model.
- `constitutional` Trace critique, revision and preference generation. SFT fits revised answers.
- `chain-of-thought` Compare direct and worked answers. Traces covers training on generated steps.
- `self-consistency` Aggregate answers across samples. Verifiers introduces a learned selection rule.
- `verifiers` Separate candidate coverage from ranking accuracy. Process-rewards changes the scoring unit.
- `process-rewards` Score intermediate steps and test aggregation. Search uses scores for expansion.
- `search` Follow competing partial solutions under a node budget. Test-time-compute compares allocations.
- `rlvr` Turn a checkable outcome into a reward. Distinguish verification from learned preferences.
- `grpo` Compute group-relative advantages and inspect equal rewards. PPO supplies the ratio comparison.
- `test-time-compute` Allocate extra samples or search by difficulty. Separate coverage from selected accuracy.
- `o1-generation` Separate reported training, voting and selection gains. Flag undisclosed recipe details.
- `r1-generation` Trace documented reinforcement and distillation stages. GRPO supplies the update rule.
- `reasoning-after-r1` Compare dated recipes at stated budgets. Frontier-today broadens the model set.
- `kv-cache` Count saved projections and persistent bytes. MQA and GQA change head counts.
- `prefill-decode` Compare arithmetic and bandwidth per phase. Continuous-batching schedules requests.
- `continuous-batching` Admit new sequences between steps. Paged-attention manages their storage.
- `paged-attention` Map logical tokens to physical blocks and count waste. Leave scheduling separate.
- `speculative-decoding` Derive acceptance and residual sampling. Distinguish fewer target calls from changed sampling.
- `long-context` Separate storage, positional reach and usable recall. RoPE addresses only position.
- `agents-tools` Trace action, observation and failure propagation. Evaluation must specify available tools.
- `evaluation` Fix prompts, sampling, scoring and uncertainty. Contamination audits exposure.
- `contamination` Test exact and paraphrased overlap. Generalisation requires credible held-out data.
- `interpretability` Separate probe evidence from intervention effects. Connect to linear classifiers.
- `frontier-today` Date the comparison and label estimates. Use evaluation controls before ranking.

## Existing Part 8 opening

- `tour` Follow matched image and caption preferences under a shared rotation. Leave implementation to repository and loss derivation to affinity.
