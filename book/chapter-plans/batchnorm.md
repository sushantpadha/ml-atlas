---
title: "Batch norm"
part: 2
tier: standard
status: planned
map-parent: residual
question: "How can a layer keep its activation scale manageable during training?"
essence: "Batch norm standardises each feature using batch statistics, then learns a scale and offset."
graph-edges:
  needs: [mlp, variance, backprop]
research:
  pack: true
  sources: [d2l]
---

## Old plan, to trim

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

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

- `batchnorm`, p. 2 (drifting bias), pp. 3-4 (algorithms), p. 5 (scale), p. 7 (14 times fewer steps): original.
- Invariance holds per neuron for batch norm, but only for the whole matrix for layer norm on its output. A pre-norm transformer normalises the input of a block, so its weights are not scale-invariant (`layernorm` p. 4) and sections 4-5 do not transfer.
