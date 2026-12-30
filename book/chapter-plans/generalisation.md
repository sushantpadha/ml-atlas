---
title: "Train and test error"
part: 1
tier: full
status: reviewed
tour: true
map-parent: recipe
question: "How do we tell whether a model learned beyond its training examples?"
essence: "Compare training performance with an independent held-out sample drawn from the target distribution."
graph-edges:
  needs: [recipe, sampling]
research:
  pack: true
  sources: [randomlabels, recht, d2lgeneral, ssbd, esl, blumhardt, dworkholdout]
---

## Topics

- exam: Training error and held-out error
- noise: The error of a fixed predictor
- choose: Selecting among models
- reuse: Adaptive reuse of a validation set
- classes: Infinite classes
- stability: Stability and regularisation
- same: New data from a different distribution
- decomposition: Bias and variance across training sets
- modern: Interpolation, random labels and language models
- limits: Limits and open questions
- appendix-mcdiarmid: Appendix: McDiarmid's inequality
- appendix-sauer: Appendix: the Sauer-Shelah-Perles lemma
- appendix-other: Appendix: no free lunch and PAC-Bayes

## Old plan, to trim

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

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

**Essence.** Training error is a biased estimate of future error because the same sample chose the model. The size of the bias is governed by how many models the sample could have chosen among, or by how much the choice depends on any one example.
5. *Stability and regularisation.* A second route that inspects the algorithm: the expected gap equals average replace-one sensitivity, and an L2 penalty bounds it.

**Neighbours.** `linear` proves the peak at d = B and minimum-norm interpolation: state and link. `ridge` owns shrinkage. `svm` owns margins and the leave-one-out bound. `kernels` and `ntk` own their function spaces. Covers `recipe` (section 1), `bias-variance-tradeoff`, `double-descent` and the theory of `regularisation`. Dropout, early stopping and augmentation stay in the satellite.

**Open points.**
- Validation candidates must be fixed before the validation set is used. Under adaptive tuning k is not the number of trials, so the 0.023 example does not apply. Add the adaptive bound.
- `nagarajan19` concerns two-sided bounds in constructed settings. Do not write that uniform convergence fails for all deep networks.
- `recht19` attributes most of the drop to distribution shift, and this is an inference.
- ESL is missing: `.sources/esl/esl.pdf` is a 404 page.
- Likely mistake: treating the bias-variance curve as a theorem.
