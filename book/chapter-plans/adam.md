---
title: "Adam"
part: 0
tier: full
status: reviewed
tour: true
map-parent: momentum
question: "How can step sizes adapt to each parameter's recent gradients?"
essence: "Adam divides a bias-corrected first-moment estimate by the square root of a bias-corrected second-moment estimate."
graph-edges:
  needs: [momentum, variance]
research:
  pack: true
  sources: [adam, amsgrad, adam-converge, adamw, adagrad, rmsprop, radam, prenorm, mayarats19, kosson24, kunstner24, wilson17, choi19, murphy]
---

## Topics

- introduction: One step size for unequal coordinates
- preconditioning: Diagonal preconditioning and AdaGrad
- moments: Moment estimates and bias correction
- step-size: Scale invariance and the step bound
- signal-noise: Signal, noise and curvature
- convergence: Failure of convergence and its repairs
- decoupled-decay: Decoupled weight decay
- warmup: Learning rate warmup
- evidence: Evidence on language tasks and generalisation
- variants: Variants and their memory costs
- limits: Limits and open questions
- counterexample: Appendix: A periodic problem on which Adam fails
- amsgrad-bound: Appendix: The AMSGrad regret bound without momentum
- radam: Appendix: The RAdam variance correction

## Old plan, to trim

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

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

**Essence.** Adam divides an average of recent gradients by their recent root mean square, coordinate by coordinate. The gradient's units cancel, so the learning rate alpha sets how far a weight moves, and the consistency of the gradient's sign sets how much of that distance is used.

**Main result.** Let m_t and v_t be exponential averages of g and g^2 from zero, with beta1^2 < beta2, eps = 0 and v_t > 0. Multiplying a coordinate's whole gradient sequence by c > 0 leaves its updates unchanged. For large t each update is at most alpha (1 - beta1)/sqrt((1 - beta2)(1 - beta1^2/beta2)), which is 7.27 alpha at the defaults. A constant gradient gives exactly alpha, and zero-mean independent noise about 0.23 alpha in root mean square (ours). Proof: homogeneity, then Cauchy-Schwarz on the two weighted sums.
8. *Warmup.* At t = 1 every coordinate moves by alpha on one sample. Rival accounts: post-norm gradients, large batches.

**Open points.**
- `adam` pp. 2-3 states a bound of 3.16 alpha, reached by a single spike. Gradients growing by beta2/beta1 = 1.11 per step approach 7.27 alpha (ours, simulated). The paper also says "approximately bounded", so recheck before calling it wrong.
- Order of quantifiers: Reddi et al. choose the problem after the betas. Zhang et al. fix the problem, need large beta2, and in general reach only a neighbourhood.
- Invariance is to gradient scale, not to reparametrisation of w, and eps breaks it.
- `adamw` does not multiply decay by alpha. Check PyTorch.
- `prenorm` finds that SGD needs warmup too, against RAdam.
- AdaGrad, RMSProp, Adafactor and Shampoo not opened.
