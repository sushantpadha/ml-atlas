---
title: "Gradient descent and SGD"
part: 0
tier: full
status: reviewed
tour: true
map-parent: null
question: "How can a model improve without evaluating the entire dataset each step?"
essence: "SGD updates parameters using a gradient estimated from a sampled batch."
graph-edges:
  needs: [gradients, sampling]
research:
  pack: true
  sources: [bcn18, goyal17, shallue19, mccandlish18, sutskever13, lessard16, kidambi18, sgdr, smith18, keskar17, dinh17, zhang-heavytail, rr20, bottou-bousquet, robbins-monro, murphy, ssbd]
---

## Topics

- introduction: Finite-sum minimisation and stochastic approximation
- sampling: Unbiased gradient estimates
- one-step: Expected descent in one stochastic step
- convergence: Strong convexity and constant-step convergence
- decay: Learning rate decay
- batch-size: Batch size and linear learning rate scaling
- cost: Component-gradient cost at a target accuracy
- momentum: Momentum and quadratic conditioning
- evidence: Empirical comparisons of update rules and batch sizes
- variants: Optimisation regimes and method selection
- limits: Limits of the stochastic gradient model
- sampling-order: Appendix: Sampling without replacement and reshuffling
- iterate-noise: Appendix: Gradient noise that depends on the iterate
- diminishing: Appendix: Convergence with diminishing steps
- inverse-time: Appendix: The inverse-time convergence bound
- noise-scale: Appendix: A local gradient noise scale
- averaging: Appendix: Iterate averaging
- spectral: Appendix: Heavy-ball roots and stationary covariance
- nonconvex: Appendix: Expected gradient norms for nonconvex objectives
- generalisation-budgets: Appendix: Generalisation at different budgets
- variance-reduction: Appendix: Variance reduction for finite sums

## Old plan, to trim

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

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

8. *Momentum.* With noise handled, the remaining cost is conditioning: kappa becomes sqrt(kappa) on quadratics.

**Open points.**
- `bcn18` uses a more general second-moment assumption. Our form sets its mu = M_G = 1, M = sigma^2/B. Recheck the algebra.
- The floor is an upper bound. On f = w^2/2 the exact value is eta sigma^2/(2(2 - eta)), about half of it (ours, simulated at eta = 0.1).
- sqrt(kappa) for heavy ball holds for quadratics. Do not extend it to all strongly convex f or to noisy gradients.
- Claims that small batches generalise better are disputed. `shallue19` finds no evidence that larger batches hurt.
