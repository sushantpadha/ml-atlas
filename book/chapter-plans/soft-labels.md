---
title: "Soft labels"
part: 5
tier: full
status: reviewed
tour: true
map-parent: redundancy
question: "What does a teacher know beyond the right answer?"
essence: "Its probabilities tell the student which wrong answers resemble the right one."
graph-edges:
  needs: [softmax, entropy]
research:
  pack: true
  sources: [kd, bucila-compression, ba-caruana-logits, dkd, muller-label-smoothing, menon-probability-targets, cho-hariharan, stanton-fidelity, phuong-lampert, tiny]
---

## Topics

- winner: Log odds at a shared temperature
- match: Cross-entropy minimisation in the student logits
- temperature: The high-temperature limit of cross-entropy
- mix: Joint fitting with observed labels
- conditional: Conditional probabilities over incorrect classes
- alternatives: Targets for model compression
- evidence: Teacher accuracy, probability estimates and student fidelity
- limits: Limits and open questions
- linear: Appendix: The span of the transfer inputs
- decoupled-curvature: Appendix: Reweighting and convexity
- high-temperature-bound: Appendix: Error at finite temperature

## Old plan, to trim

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

## Old frame lines that differ, to trim

**Main result.** Fix $C$ aligned classes, finite teacher logits $v$, student logits $z$ and $T>0$. Write $p=\mathrm{softmax}(v/T)$ and $q=\mathrm{softmax}(z/T)$. The excess cross-entropy over $H(p)$ is $D_{\rm KL}(p\|q)$, so an unrestricted student minimises the loss exactly when all logit differences agree. For fixed logits as $T$ grows,
1. **Introduction and history of model compression.** Begin with the cost of evaluating an ensemble. Follow the move from fitting its outputs by regression to Hinton, Vinyals and Dean's temperature parameter.
6. **Evidence and limits of soft targets.** Hinton et al. report 146 versus 74 MNIST test errors for the smaller network without and with the auxiliary task at $T=20$. Ask which incorrect distinctions a confident teacher suppresses.
