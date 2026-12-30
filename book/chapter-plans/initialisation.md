---
title: "Initialisation and variance"
part: 2
tier: full
status: reviewed
tour: true
map-parent: activations
question: "Why can a deep network fail before its first update?"
essence: "Weights that are too large or small make signals and gradients explode or vanish across layers."
graph-edges:
  needs: [mlp, activations, variance]
research:
  pack: true
  sources: [glorot10, he15, poole16, schoenholz17, pennington17, haninnica, resnet, deesmith]
---

## Topics

- introduction: Introduction and history
- symmetry: Symmetry and random weights
- linear: Variance propagation in linear layers
- activations: Activation functions
- mean-field: The mean-field recursion and criticality
- finite-width: Finite width and the spectrum of the Jacobian
- residual: Residual connections
- normalisation: Normalisation
- evidence: Evidence
- limits: Limits and open questions
- appendix-correlation: Appendix: The correlation map
- appendix-orthogonal: Appendix: Orthogonal weights
- appendix-convolution: Appendix: Convolutional fan counts
- appendix-fluctuation: Appendix: The general fluctuation theorem
- appendix-scaling: Appendix: Learning rates and width

## Old plan, to trim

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

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

**Essence.** A deep network multiplies signals and gradients by one random factor per layer, so any mean factor other than one compounds exponentially with depth. Initialisation chooses the weight variance that makes the factor one. Residual connections and normalisation reduce the dependence on that choice.

**Main result.** For layers h^l = W^l phi(h^(l-1)) + b^l with independent Gaussian weights of variance sigma_w^2/n and biases of variance sigma_b^2, as width grows the mean squared preactivation obeys q^l = sigma_w^2 E[phi(sqrt(q^(l-1)) z)^2] + sigma_b^2, with z standard normal. Squared gradients scale per layer by chi = sigma_w^2 E[phi'(sqrt(q) z)^2]. Depth is harmless only near chi = 1. For ReLU without bias both factors are sigma_w^2/2, giving variance 2/n. Proof: condition on the previous layer, whose outputs make h^l Gaussian, then apply the law of large numbers.
7. *Residual connections.* Changes the factor to 1 + alpha^2, so alpha^2 of order 1/L suffices.
8. *Normalisation.* Resets scale at every step, where initialisation acts only at step zero.
- The gradient recursion assumes backward weights independent of forward ones (`schoenholz17` p. 6). Find the later justification and state the condition.
- 5L/n is ours, for i.i.d. Gaussian ReLU layers. Simulation gave 2.6 at n = 100, L = 50 against 2.5, and 0.63 at n = 400 against 0.625. Find the published form (Hanin, not opened).
