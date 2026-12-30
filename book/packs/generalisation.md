# Source pack: `generalisation` (anchor)

"Ours" marks a derivation or computed example made for this pack. None is new mathematics, so present it as standard and have the finisher check it. Page numbers are printed pages unless marked "PDF p.". Saved PDFs are under `library/papers/<folder>/` (section 12).

Symbols: n examples, z = (x, y), S = (z_1..z_n) i.i.d. from D, predictor h, class H, loss ℓ(h, z) ∈ [0,1], risk R(h) = E ℓ(h, z), empirical risk R̂_S(h) = (1/n) Σ ℓ(h, z_i), gap R − R̂, algorithm A, δ failure probability, ln natural. `book/notation.md` only has B for the physical batch, so n follows the entry and `svm`/`kernels`. The `linear` pack uses B for sample size: when linking, say "n here".

## 0. The entry, corrected

**Essence.** Training error is a biased estimate of future error because the same sample chose the model. The bias is bounded by the number of models the sample could have chosen among, or by how much the choice depends on any one example.

(Changed "governed by" to "bounded by": these are sufficient conditions, and section 9 has cases where the count is huge and the bias small.)

**Question.** The student can minimise a training loss, but cannot say how far the result can be trusted on new data, or how much a reused test set still proves.

**Main result** (verified). Loss in [0,1], H a finite set of k predictors fixed independently of n i.i.d. examples. With probability at least 1 − δ, every h ∈ H satisfies |R(h) − R̂(h)| ≤ sqrt(ln(2k/δ)/(2n)). At n = 10,000, δ = 0.05: 0.0136 for k = 1, 0.0230 for k = 1,000.

**Companion that must sit beside it** (adaptive reuse, section 9.1). If each of k models is chosen after seeing earlier scores, the number of trials k is *not* the k of the theorem. Replace it by the number of models the analyst *could* have submitted over all possible score histories. With one-bit feedback that is 2^k − 1, and the bound grows like sqrt(k/n), not sqrt(ln k/n). At the same n and δ with k = 1,000: **0.187** instead of 0.023.

**Other corrections to the entry**
- Stability (section 5): the L2 bound needs a loss that is convex and Lipschitz in w (or smooth and nonnegative). The identity gives only the *expected* gap.
- Neighbours: "`linear` proves the peak at d = B" is not right. The `linear` pack *states* the random-matrix theorem of Hastie et al. (Theorem 1) and says not to fake the proof; the current `linear.mdx` has no interpolation material at all. Write "`linear` states the peak and derives the minimum-norm solution", and check what the rewritten chapter contains before linking.
- Vapnik and Chervonenkis (1971) is now opened (section 1).
- ESL is now available (section 12).
- Source pages: the Bishop (167-171), ISLP (41, 439-440) and Murphy (223-228) numbers in the entry are PDF pages. Printed: Bishop pp. 147-151, Murphy pp. 193-198, ISLP section 10.8 pp. 431-432.

**Suggested core statement** (ours): *A predictor's error on a sample estimates its future error only insofar as the choice of predictor did not depend on that sample. The dependence costs at most the logarithm of the number of choices the sample could have produced, divided by n, under a square root.*

## 1. Introduction and history

### Where the student starts
Model, loss, optimiser (the `recipe` chapter) amount to **empirical risk minimisation (ERM)**: pick ĥ ∈ argmin_{h∈H} R̂_S(h). The wish is small R(ĥ). The failure: a lookup table storing S has R̂ = 0 and says nothing about new z. A measured version: [Zhang et al. 2017](https://arxiv.org/pdf/1611.03530), Table 1 (p. 6): a small Inception network on CIFAR10 reaches 100% training accuracy on true labels and on random labels; test accuracy 89.05% and 9.78%.

Material absorbed from `recipe`, keep short: squared loss for one number is minimised by the mean, absolute loss by the median ([Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) section 1.5.5, via the old chapter). Gaussian noise turns maximum likelihood into squared error. Accuracy has zero gradient almost everywhere, so a surrogate loss is trained. The bounds below apply to any loss in [0,1], so the reported loss (0-1 error) may differ from the trained one.

Questions for the chapter to answer: how far is a held-out score from the risk; what does choosing among many models cost; what if there are infinitely many; can the algorithm be judged instead of the class; how does error split over training sets; why do interpolating networks work; what does reusing a test set cost.

### Dated history
- **1968-1971, Vapnik and Chervonenkis.** [On the uniform convergence of relative frequencies of events to their probabilities](https://courses.engr.illinois.edu/ece544na/fa2014/vapnik71.pdf), Theory Probab. Appl. 16:264-280 (translation by B. Seckler; opened). The problem (p. 264): Bernoulli's theorem concerns one event; learning needs the frequencies of a whole class S of events to converge to their probabilities *simultaneously* from one sample. They define the growth function m^S(r), the maximal number of subsamples of r points cut out by the class, show it is either 2^r for all r or bounded by r^v + 1 (Lemma 1 and after, pp. 265-267), and prove Theorem 2 (p. 269): P(sup |frequency − probability| > ε) ≤ 4 m^S(2l) e^{−ε² l/8} for l ≥ 2/ε². Capacity is thus measured by behaviour on samples, not by the number of parameters. (An announcement in 1968 is widely cited; not opened.)
- **1972, Sauer; Shelah; Perles.** The same counting lemma, found independently ([Shalev-Shwartz and Ben-David](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning) (SSBD), p. 73-74). Vapnik and Chervonenkis had a form of it first (p. 266). Credit all.
- **1978-1979, Rogers and Wagner; Devroye and Wagner:** stability as a route to error bounds, for local rules such as nearest neighbours ([Feldman and Vondrák](https://arxiv.org/pdf/1902.10710) p. 2; originals not opened).
- **1984, Valiant**, [A theory of the learnable](https://people.mpi-inf.mpg.de/~mehlhorn/SeminarEvolvability/ValiantLearnable.pdf), CACM 27:1134-1142 (opened p. 1134-1135). Asks which classes of Boolean concepts can be learned from random examples, to small error with high probability, **in polynomially many steps**. The addition to Vapnik's statistics is computational. The name "probably approximately correct" is later usage.
- **1992, Geman, Bienenstock and Doursat** put the bias-variance split at the centre of neural network learning ("The price to pay for achieving low bias is high variance", quoted by [Neal et al.](https://arxiv.org/pdf/1810.08591) p. 1; original not opened).
- **1998-2002, data-dependent bounds.** Rademacher complexity (Koltchinskii; [Bartlett and Mendelson 2002](https://www.jmlr.org/papers/volume3/bartlett02a/bartlett02a.pdf)); PAC-Bayes (McAllester 1999; not opened); [Bousquet and Elisseeff 2002](https://www.jmlr.org/papers/volume2/bousquet02a/bousquet02a.pdf) uniform stability with exponential bounds.
- **2015, adaptive data analysis:** [Dwork, Feldman, Hardt, Pitassi, Reingold, Roth](https://arxiv.org/pdf/1411.2664); [Blum and Hardt](https://arxiv.org/pdf/1502.04585).
- **2017-2021:** Zhang et al. (random labels), [Belkin et al. 2019](https://arxiv.org/pdf/1812.11118) (double descent), Nagarajan and Kolter, Recht et al.

Do not claim: that Valiant introduced VC theory; that classical theory forbids interpolation from working (it gives no guarantee, which is different); that double descent was discovered in 2019 (the name was; see section 7).

## 2. Error of a fixed predictor

**Fixed** means chosen without looking at the test sample. Then ℓ(h, z_i) are i.i.d. with mean R(h), so E R̂(h) = R(h), Var R̂(h) = Var ℓ / n. For 0-1 loss with accuracy a the standard error is sqrt(a(1−a)/n): 0.03 at a = 0.9, n = 100; 0.015 at n = 400; 0.003 at n = 10,000 (ours).

**Hoeffding** (SSBD Lemma 4.5, p. 56; proof in their Appendix B): θ_i i.i.d. with mean μ in [a,b], then P(|mean − μ| > ε) ≤ 2 exp(−2nε²/(b−a)²).

**Theorem 1** (SSBD Theorem 11.1, p. 146). Loss in [0,1], h fixed independently of the n test examples: with probability ≥ 1 − δ, |R̂(h) − R(h)| ≤ sqrt(ln(2/δ)/(2n)).   (1)
Proof: set 2e^{−2nε²} = δ.
Reading: a 95% interval of half width 0.0136 at n = 10,000. To guarantee ±0.01 needs n = 18,445 (ours). Quadrupling n halves the width. Note (1) makes no use of the variance; the normal approximation 1.96·sqrt(a(1−a)/n) = 0.006 at a = 0.9 is much tighter but asymptotic (ours).
(1) is a statement over the draw of the test set. It is not "the probability that R lies in this particular interval" in a Bayesian sense.

**Why training data break it.** ĥ depends on S, so ℓ(ĥ, z_i) no longer has mean R(ĥ). Exact size in one case (standard, ours; [ESL](https://hastie.su.domains/ElemStatLearn/) eq. 7.12, p. 224 gives the in-sample form): least squares with d weights on n examples, targets y = Xw* + ε, noise variance σ². Fitted values Hy with H the projection, tr H = d. Training residual (I−H)ε; on fresh noise ε′ at the *same inputs*, ε′ − Hε. Hence
E train = σ²(1 − d/n),  E new = σ²(1 + d/n).   (2)
With n = 20, d = 10: 0.5σ² against 1.5σ². The fit absorbed noise worth σ²d/n: it makes the training error look better by that much and the new error worse by that much. Same inputs is an assumption; `linear` treats random inputs.

**Held-out set.** Split once, fit on one part, apply (1) to the other. Cost: fewer training examples.

## 3. Selection and uniform convergence

### The problem with choosing
k models, the best held-out score reported. Ours, exact binomial computation (the old chapter's figure): k coin-tossing classifiers on n questions, expected best accuracy:

| n | k = 1 | 10 | 100 | 1,000 |
| --- | --- | --- | --- | --- |
| 100 | 50% | 58% | 62.5% | 66% |
| 10,000 | 50% | | | 51.6% |

The winner is exactly as worthless on fresh questions. The excess grows like sqrt(ln k / n).

### Main theorem
**Theorem 2** (SSBD Corollary 4.6, p. 57, stated there as a sample complexity; Theorem 11.2, p. 147; also [Murphy](https://probml.github.io/pml-book/book1.html) Theorem 5.4.1, p. 197). H = {h_1..h_k} fixed independently of S. With probability ≥ 1 − δ,
for all h ∈ H: |R̂_S(h) − R(h)| ≤ ε_k = sqrt(ln(2k/δ)/(2n)).   (3)
**Proof.** For each h the bad event {|R̂(h) − R(h)| > ε} has probability ≤ 2e^{−2nε²} by Hoeffding, since h does not depend on S. Union bound: some h is bad with probability ≤ 2k e^{−2nε²}. Set this to δ. No independence *between* the models is used.
The step that matters: the statement is uniform, holding for all h at once, so it still holds for whichever h the data lead us to pick.

| k | 1 | 10 | 100 | 1,000 | 10,000 | 10^6 |
| --- | --- | --- | --- | --- | --- | --- |
| ε_k (n = 10,000, δ = 0.05) | .0136 | .0173 | .0204 | .0230 | .0254 | .0296 |

(ours). A million candidates cost about twice one.

**Corollary (ERM).** If (3) holds with ε and ĥ minimises R̂, then R(ĥ) ≤ min_h R(h) + 2ε. Proof: R(ĥ) ≤ R̂(ĥ) + ε ≤ R̂(h) + ε ≤ R(h) + 2ε for every h. (SSBD Lemma 4.2, p. 54.) So the number of examples for excess risk ε with a finite class is about 2 ln(2k/δ)/ε² (SSBD p. 57).

**Three uses of one theorem.** Test set: k = 1. Validation search: k = number of configurations, on condition that the list is fixed before the validation labels are seen and the models are trained on separate data (SSBD p. 147: H may depend on the training set, since validation data are independent of it). Finite class learned by ERM: apply (3) to the training set.
"Discretisation trick" (SSBD p. 57-58): p parameters of 32 bits give k ≤ 2^{32p}. For p = 1,000, n = 10,000, the bound is 1.05: vacuous (ours). This motivates sections 4 and 5.

**Structural risk and three piles.** Train (fit), validation (choose), test (report once). Model selection curve: training error falls with complexity, validation error is often U-shaped (SSBD section 11.2.3, p. 148-149).

### Cross-validation ([ESL](https://hastie.su.domains/ElemStatLearn/) section 7.10, pp. 241-249; Murphy 5.4.3, p. 196)
Split into K folds; for each fold train on the other K − 1 and score on it; average. K = n is leave-one-out. Then refit on all data. Facts to use:
- It estimates mainly the **expected** error of the *procedure* over training sets, not the error of the particular model fitted (ESL p. 241-242; section 7.12, pp. 254-257: in their simulation 10-fold and leave-one-out estimates were for the most part negatively correlated with the true conditional error).
- Bias from smaller training sets: 5-fold on 50 examples trains on 40; if the learning curve is steep there it overestimates error (p. 243). Recommended compromise: K = 5 or 10 (p. 243). Cost K fits.
- One-standard-error rule: choose the simplest model within one standard error of the best (p. 244).
- **No Hoeffding bound of the form (1) with n** follows directly, because the fold scores share training data and are not independent (ours; say only this).
- **The wrong way** (ESL 7.10.2, pp. 245-247): n = 50, two balanced classes, p = 5,000 Gaussian features independent of the labels, so true error 50%. Select the 100 features most correlated with the labels on *all* data, then cross-validate 1-nearest-neighbour: average CV error **3%** over 50 simulations. Every step that uses labels must be inside the folds. Unsupervised screening (for example by variance) may precede the split.
- Recht-independent leaks to name: preprocessing statistics computed on all data; the same patient, ship or page on both sides (split by the repeating unit); predicting the future needs a split by date (old chapter text; standard).

## 4. Infinite classes

k is infinite, but on n points only finitely many behaviours differ. Two measures.

### Rademacher complexity (SSBD ch. 26, pp. 375-381)
Let F = {z ↦ ℓ(h, z)}, σ_i uniform ±1 independent. **Empirical Rademacher complexity**
Rad(F∘S) = (1/n) E_σ sup_{f∈F} Σ σ_i f(z_i).   (4)
It measures how well the class correlates with pure noise on these inputs.

**Theorem 3.** Loss in [0,1]. With probability ≥ 1 − δ, for all h simultaneously,
R(h) ≤ R̂_S(h) + 2 E_S Rad(F∘S) + sqrt(ln(1/δ)/(2n)).   (5)
(Constants: standard one-sided form, ours to assemble; Bartlett and Mendelson Theorem 5(b), JMLR 3 p. 465, give the 0-1 version with their normalisation; SSBD Theorem 26.5 gives the looser two-constant form c·sqrt(2 ln(2/δ)/n) for |ℓ| ≤ c, and a data-dependent version R(h) − R̂(h) ≤ 2 Rad(F∘S) + 4c·sqrt(2 ln(4/δ)/n).)

**Proof.** Φ(S) = sup_h (R(h) − R̂_S(h)). (a) Concentration: changing one example changes Φ by at most 1/n, so McDiarmid gives Φ ≤ EΦ + sqrt(ln(1/δ)/(2n)) (appendix A). (b) Symmetrisation (SSBD Lemma 26.2, pp. 376-377): draw a ghost sample S′. R(h) = E_{S′} R̂_{S′}(h), and sup of an expectation ≤ expectation of sup, so EΦ ≤ E sup (1/n) Σ (f(z′_i) − f(z_i)). Since z_i and z′_i are exchangeable, swapping any pair does not change the law, so a random sign σ_i may multiply each difference. Split the sup into two and use that −σ has the law of σ: EΦ ≤ 2 E Rad. ∎
Symmetrisation replaces the unknown D by coin flips on data we have. It is the mathematical form of Zhang's random-label test: a class that can fit ±1 labels perfectly has Rad ≈ 1/2 for 0-1 loss and the bound says nothing ([Zhang et al.](https://arxiv.org/pdf/1611.03530) section 2.2, p. 5).

**Calculus.** Rad(cA + a₀) ≤ |c| Rad(A); convex hull does not change it; a ρ-Lipschitz map multiplies it by at most ρ (contraction) (SSBD Lemmas 26.6-26.9, pp. 379-381).

**Massart** (SSBD Lemma 26.8, p. 380): for N vectors in R^n, Rad(A) ≤ max_a ‖a − ā‖ sqrt(2 ln N)/n. Proof: log-sum-exp bounds the max; Jensen; E e^{σa} ≤ e^{a²/2}; optimise the scale. So a finite class has Rad ≤ sqrt(2 ln k / n), recovering Theorem 2 up to constants.

### VC dimension
For binary h, a set C is **shattered** if H realises all 2^{|C|} labellings on it. VCdim = size of the largest shattered set. **Growth function** τ_H(n) = max number of distinct labellings of n points. **Sauer-Shelah-Perles** (SSBD Lemma 6.10, p. 74): VCdim = D implies τ(n) ≤ Σ_{i≤D} C(n,i), and ≤ (en/D)^D for n > D + 1. So exponential growth up to D, polynomial after.
Examples (standard): thresholds on a line, D = 1; intervals, D = 2; half-spaces with offset in R^d, D = d + 1.

**Corollary (ours, from (5), Massart, Sauer).** The loss vectors form at most (en/D)^D points in {0,1}^n of norm ≤ sqrt(n), so
R(h) ≤ R̂(h) + 2 sqrt(2D ln(en/D)/n) + sqrt(ln(1/δ)/(2n)).   (6)
Numbers (ours, δ = 0.05, D = 10): 0.26 at n = 10,000; 0.033 at n = 10^6. Vapnik and Chervonenkis's own Theorem 2 gives 0.27 at n = 10,000.
**Fundamental theorem** (SSBD Theorem 6.8, p. 72-73): for binary classification with 0-1 loss, learnability by ERM, uniform convergence and finite VC dimension are equivalent, with sample complexity of order (D + ln(1/δ))/ε² in the agnostic case. The log in (6) is removable. This equivalence **fails** for general learning problems (SSBD Remark 6.3, p. 73; [Feldman and Vondrák](https://arxiv.org/pdf/1902.10710) p. 2: for some stochastic convex problems stability beats uniform convergence by a factor sqrt(d)).
Worst case over D: VC bounds ignore the data distribution, Rademacher complexity does not.

## 5. Stability and regularisation

Inspect the algorithm instead of the class. S^{(i)} = S with z_i replaced by an independent z′.

**Theorem 4** (SSBD Theorem 13.2, p. 174; [Bousquet and Elisseeff](https://www.jmlr.org/papers/volume2/bousquet02a/bousquet02a.pdf) Lemma 7). For any algorithm, with i uniform on 1..n,
E[R(A(S)) − R̂_S(A(S))] = E[ℓ(A(S^{(i)}), z_i) − ℓ(A(S), z_i)].   (7)
**Proof.** z′ and z_i are i.i.d., so swapping names gives E R(A(S)) = E ℓ(A(S), z′) = E ℓ(A(S^{(i)}), z_i). And E R̂_S(A(S)) = E ℓ(A(S), z_i). Subtract. ∎
So the expected gap is exactly the average advantage an example gets by being in the training set. It is an identity, with no assumption on H. An algorithm ignoring its data is perfectly stable and useless.

**Theorem 5** (SSBD Lemma 13.5, Corollary 13.6, pp. 175-177). ℓ(·, z) convex and ρ-Lipschitz in w; A(S) = argmin_w R̂_S(w) + λ‖w‖². Then E[gap] ≤ 2ρ²/(λn).   (8)
**Proof.** f_S(w) = R̂_S(w) + λ‖w‖² is 2λ-strongly convex, so f_S(v) − f_S(u) ≥ λ‖v − u‖² at its minimiser u = A(S). Take v = A(S^{(i)}). Rewrite f_S(v) − f_S(u) through f_{S^{(i)}}: since v minimises it, only the two differing examples remain:
λ‖v−u‖² ≤ [ℓ(v,z_i) − ℓ(u,z_i)]/n + [ℓ(u,z′) − ℓ(v,z′)]/n ≤ 2ρ‖v−u‖/n.
So ‖v−u‖ ≤ 2ρ/(λn), and Lipschitzness gives ℓ(v,z_i) − ℓ(u,z_i) ≤ 2ρ²/(λn). Apply (7). ∎
No count of parameters appears: the bound is dimension free.
Smooth nonnegative loss instead: E gap ≤ (48β/(λn)) E R̂ for λ ≥ 2β/n (SSBD Corollary 13.7, p. 178).
**Tradeoff** (SSBD 13.4): larger λ lowers the gap and raises the training loss. With ‖x‖ ≤ 1 and ‖w‖ ≤ W, ridge-type rules reach excess risk ε with n of order W²/ε² (SSBD Theorem 13.1, p. 173, with constant 150 for their squared loss). Choosing λ = sqrt(2ρ²/(W²n)) gives excess risk ρW sqrt(8/n) (SSBD Corollary 13.9, p. 179, their B is our W).

**High probability** (Bousquet and Elisseeff, Definition 6 and Theorem 12): uniform stability β (leaving one example out changes the loss at every point by ≤ β), loss in [0,M]: with probability ≥ 1 − δ, R ≤ R̂ + 2β + (4nβ + M) sqrt(ln(1/δ)/(2n)). Useful only if β = O(1/n). Sharpened to O(β ln n ln(n/δ) + sqrt(ln(1/δ)/n)) by [Feldman and Vondrák 2019](https://arxiv.org/pdf/1902.10710) (abstract). Kernel methods with regulariser λ‖f‖² have β ≤ σ²κ²/(2λn) (Bousquet and Elisseeff Theorem 22; σ Lipschitz constant, κ² bound on k(x,x)).
**SGD** ([Hardt, Recht, Singer](https://arxiv.org/pdf/1509.01240) Theorem 3.8, p. 9): convex, β-smooth, L-Lipschitz loss and step sizes α_t ≤ 2/β: uniform stability ≤ (2L²/n) Σ_{t≤T} α_t. Fewer or smaller steps generalise better in this bound. Non-convex: Theorem 3.12, needs step sizes c/t.
**Limit:** uniform stability does not look at the labels, so it cannot separate true from random labels (Zhang et al. p. 5, section 2.2).

**Neighbours:** `ridge` owns shrinkage; `svm` owns margins and the leave-one-out bound (number of leave-one-out errors ≤ number of support vectors): link it here as a stability argument.

## 6. Bias and variance

Bounds above are worst case. For squared error there is an exact split if one averages over training sets.
**Setting.** y = f(x) + ε, E ε = 0, Var ε = σ², ĥ_S trained on random S, ε independent of S. Let m(x) = E_S ĥ_S(x).
**Theorem 6** ([ESL](https://hastie.su.domains/ElemStatLearn/) eq. 7.9, p. 223; [Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) eqs. 3.36-3.44, pp. 148-149; [ISLP](https://www.statlearning.com/) eq. 2.7, section 2.2.2). At fixed x,
E(y − ĥ_S(x))² = σ² + (f(x) − m(x))² + E_S(ĥ_S(x) − m(x))².   (9)
noise, squared bias, variance.
**Proof.** y − ĥ = ε + (f − m) + (m − ĥ). Square. ε has mean zero and is independent of S; m − ĥ has mean zero; f − m is a number. All cross terms vanish. ∎
Averaging over x gives the same for the risk.
**Worked example** (ours, the old `bias-variance-tradeoff` chapter, checked by `checks/bias-variance-tradeoff.py`): true curve sin x on [0,6], 15 fixed places, noise σ = 0.4, polynomial fits, 20,000 simulated training sets. Degree 1: bias² 0.184, variance 0.020. Degree 3: bias² < 0.005, variance 0.038, smallest sum. Degree 10: variance about 0.155. Training error 0.35, 0.12, 0.04 at degrees 1, 3, 10: it falls throughout. Noise 0.16.
**Least squares variance.** Averaged over the training inputs it is σ²d/n (ESL eq. 7.12, p. 224). Line: 0.16·2/15 = 0.021.
**The curve is not a theorem.** (9) is an identity. "Bias falls and variance rises with complexity" is an observation about some model families (ESL p. 223 says "typically"). Bishop himself notes its limited practical value, since it needs many data sets (end of section 3.2).
**Other losses.** For 0-1 loss the error is not bias² + variance: ESL section 7.3.1 (p. 226): estimation errors on the right side of the boundary cost nothing. Analogues for cross-entropy exist via Bregman divergences ([Yang et al.](https://arxiv.org/pdf/2002.11328) eq. 3).
**Averaging.** M independent copies: variance/M, bias unchanged; correlated copies gain less (random forests, self-consistency; see old chapter).
**Diagnosis** (old chapter, standard): train and validation both high and close means bias; low train and much higher validation means variance.
**Evidence in networks.**
- [Neal et al. 2018](https://arxiv.org/pdf/1810.08591) (abstract, Fig. 1): for fully connected networks, both bias and variance can *decrease* with width; they report that Geman et al.'s own neural network figures did not support the claim that bias falls while variance rises.
- [Yang et al. 2020](https://arxiv.org/pdf/2002.11328), section 3: ResNet34 on CIFAR10 (n = 25,000 per split): bias² falls monotonically with width, variance rises then falls (unimodal). Sum of the two gives a falling, U-shaped or double-descent curve depending on their relative sizes (Fig. 1). Label noise enlarges variance and produces double descent. Figure 6.

## 7. Interpolation and double descent

**Interpolation:** zero training error. Classical advice: it overfits. Belkin et al. quote a textbook (their reference [21], p. 221) saying a model with zero training error "will typically generalize poorly" (p. 2). Sections 4 and 6 do not prove that: a bound that is vacuous is silent, and (9) holds for every method.

**The phenomenon** ([Belkin, Hsu, Ma, Mandal](https://arxiv.org/pdf/1812.11118), pp. 2-6). Plot test error against model size. U shape first; a peak where the model can only just interpolate (the **interpolation threshold**, parameters about n, or n × classes); then a second fall, sometimes below the first minimum. Among all interpolants they take the smallest-norm one; a larger class contains interpolants of smaller norm (pp. 3, 6), so the inductive bias, not the parameter count, matters. Data (Fig. 2, p. 5): random Fourier features on MNIST with n = 10^4: test error peaks at N = 10^4 features (88% zero-one in the plot's top tick), the coefficient norm peaks there too, and at N = 60,000 the error is near the kernel machine's. Also seen for small neural networks, random forests and boosting (sections 2-3). Under the same heading: SGD non-convergence can hide the curve in networks, and for ImageNet-size data the threshold is beyond common models (p. 7).

**Deep networks** ([Nakkiran et al. 2019](https://arxiv.org/pdf/1912.02292), pp. 1-2): ResNet18 of varying width on CIFAR-10 with 15% label noise shows the peak and second descent; also as a function of training epochs. They define effective model complexity (the largest n the training procedure can fit to near zero error). Sample-wise: increasing n shifts the peak right, and there are settings where 4.5× more data gives worse test error. Early stopping helped mainly near the threshold; the peak is accentuated by label noise.

**Theory in one line, proofs in `linear`.** For minimum-norm least squares with isotropic features, limiting excess risk σ²γ/(1−γ) for γ = d/n < 1 and r²(1 − 1/γ) + σ²/(γ−1) for γ > 1, r² = ‖w*‖² ([Hastie, Montanari, Rosset, Tibshirani](https://arxiv.org/pdf/1903.08560), Theorem 1). Diverges at γ = 1; for this well-specified model the second descent never beats the best γ < 1. State and link, no proof.

**The peak is removable.** Optimally tuned ridge regression has test risk monotone in n and d for isotropic Gaussian linear models ([Nakkiran, Venkat, Kakade, Ma](https://arxiv.org/pdf/2003.01897), abstract and Fig. 1). Not proved in general.

**Worked figure** (ours, old `double-descent` chapter, `checks/double-descent.py`): 40 examples, 10 inputs, target x₁ + 0.5 x₂x₃, noise 0.1, p random cosine features, smallest-norm fit, 60 runs. Error about 0.8 near 16 features, in the thousands at p = 40, about 0.2 at p = 1000; with penalty 0.1 no wall, about 0.3 at the end.

**History.** The name is Belkin et al.'s. The phenomenon for linear fits is older (Vallet et al. 1989, Opper et al. 1990, Duin 2000, as surveyed by [Loog et al.](https://arxiv.org/pdf/2004.04328); originals not opened; the survey was opened for the `linear` pack, not for this one).

## 8. Evidence

### 8.1 Random labels ([Zhang et al. 2017](https://arxiv.org/pdf/1611.03530); CACM version 2021 [same arXiv id, v1 not checked])
- CIFAR10, Table 1 (p. 6), Inception (1,649,402 parameters): train 100.0 / test 89.05 with random crop and weight decay; 100.0 / 85.75 with neither; random labels 100.0 / 9.78.
- Random pixels and Gaussian noise are fitted too (p. 4). Time to overfit grows only by a small factor (Fig. 1b).
- ImageNet, random labels: 95.20% training top-1 (p. 5). Removing explicit regularisers costs about 18% top-1 on ImageNet, leaving 59.80% (p. 7). So regularisers help but are not the reason (p. 8).
- Theorem 1 (p. 8): a two-layer ReLU network with 2n + d weights can represent any function on n points in R^d.
- Fig. 1c: with partly corrupted labels the training error stays zero and test error rises smoothly to 90%.
**Conclusion, stated exactly:** no quantity that depends only on the hypothesis class and inputs (VC dimension, worst-case or label-blind Rademacher complexity, uniform stability) can separate the two runs, since both use the same class and inputs. It does not show that all capacity-based reasoning fails: data-dependent and algorithm-dependent quantities (norms, PAC-Bayes) differ between the runs.
The theory is not contradicted: (6) with D in the millions and n = 50,000 just exceeds 1.

### 8.2 Uniform convergence can fail ([Nagarajan and Kolter 2019](https://arxiv.org/pdf/1902.04742))
- Experiment (section 2, pp. 3-4): depth-5 width-1024 networks on MNIST: test error falls like n^{−0.43}, while several published norm-based bounds *grow* with n (at least like n^{0.68}), at small batch size.
- Theorem 3.1 (p. 7): a linear classifier in K + D dimensions, D much larger than n, one gradient step: generalisation error ≤ ε, yet even the tightest *two-sided* uniform bound, restricted to the outputs the algorithm actually produces, is ≥ 1 − ε. Idea: the set S′ with the noise coordinates negated is as likely as S and is completely misclassified by the classifier learned on S. Also ReLU and infinite-width examples.
- **Limits** (Remark 3.1, p. 8): constructed distributions; two-sided only; not a claim about one-sided bounds, explicit regularisation (p. 3), or all deep networks. Do not overstate.
- Reply: [Negrea, Dziugaite, Roy 2020](https://arxiv.org/pdf/1912.04265) bound the risk through a modified surrogate predictor whose class does converge uniformly, including in a Nagarajan-Kolter style example (abstract).

### 8.3 Non-vacuous bounds
[Dziugaite and Roy 2017](https://arxiv.org/pdf/1703.11008), Table 1 (p. 7): binary MNIST, PAC-Bayes bounds for a **stochastic** network near the SGD solution: 0.161 to 0.223 (probability 0.965) for networks with 326k to 2.4M parameters, against stochastic-network test error about 0.035; VC dimension bounds are in the tens of millions. With random labels the bound is 1.352 (vacuous, correctly). The bound is for a randomised classifier, not the SGD network itself, and about five times the test error.

### 8.4 New test sets ([Recht, Roelofs, Schmidt, Shankar 2019](https://arxiv.org/pdf/1902.10811))
- New test sets built by repeating the original creation process: CIFAR-10 (2,000 images) and ImageNet (10,000) (p. 6). Drops of 3-15% (CIFAR-10) and 11-14% (ImageNet) (p. 1).
- Split (p. 3): L_S − L_{S′} = (L_S − L_D) + (L_D − L_{D′}) + (L_{D′} − L_{S′}) = adaptivity gap + distribution gap + sampling gap. Sampling alone is at most about ±1% at 95% for n = 10,000 (p. 3).
- Table 1 (p. 7): ImageNet top-1, original to new: pnasnet_large 82.9 to 72.2; resnet152 78.3 to 67.0; alexnet 56.5 to 44.0. CIFAR-10: autoaug_pyramid_net 98.4 to 95.5; vgg_15_BN 93.0 to 84.9.
- Order almost preserved. Linear fits (p. 8): new = 1.69·orig − 72.7 (CIFAR-10), 1.11·orig − 20.2 (ImageNet). Slopes above 1: gains on the old set were more than real on the new one, the opposite of diminishing returns expected from adaptive overfitting (p. 11).
- Table 2 (p. 10): three sampling rules for annotator agreement on the same candidate pool change average top-1 accuracy by −11.8%, −3.2% and +2.1%.
- **What is measured and what is inferred.** The drop is measured. That it is mostly distribution gap is the authors' inference: the two gaps cannot be separated for a single model, only argued from the trend across models. A uniform adaptivity shift shared by all models would not be excluded by the slope argument (ours).

### 8.5 Test reuse in competitions
[Roelofs et al. 2019](https://proceedings.neurips.cc/paper_files/paper/2019/file/ee39e503b6bedf0c98c388b7e8589aca-Paper.pdf): 120 Kaggle competitions, public leaderboard (reused) against private (used once). Little evidence of substantial overfitting; top submissions typically differ by under 1% accuracy; the outliers had non-i.i.d. splits or tiny test sets; "at least 10,000 examples is a reasonable minimum test set size" for accuracy competitions (p. 7). These have i.i.d. splits, so distribution shift is mostly removed (p. 9).
One explanation for the robustness ([Mania et al. 2019](https://arxiv.org/pdf/1905.12580), abstract): models submitted to one benchmark agree in their predictions far more than their accuracies force, which reduces the effective number of tests. Also [Feldman, Frostig, Hardt] on many classes (not opened).

## 9. Limits

### 9.1 Adaptive reuse of a validation set (resolves the main open point)
**What breaks.** Theorem 2 needs the list H fixed independently of the sample. If h_t is chosen after seeing scores of h_1..h_{t−1} on the validation set V, h_t depends on V, Hoeffding does not apply to it ([Blum and Hardt](https://arxiv.org/pdf/1502.04585), section 2, p. 5), and **setting k = number of trials in (3) is false**. Note that training on separate data does not help: the dependence runs through the scores.

**What still holds: count the transcript tree.** Suppose each response takes one of r values and the analyst is deterministic (for a randomised one, condition on its coins). The first model is fixed; the t-th is a function of t − 1 responses, so at most r^{t−1} models can ever be submitted at step t. The whole set F of possible submissions is fixed *before* V is drawn, with |F| ≤ Σ_{t=0}^{k−1} r^t. Apply Theorem 2 to F:
with probability ≥ 1 − δ, all k submitted models satisfy |R̂_V − R| ≤ sqrt(ln(2|F|/δ)/(2n)).   (10)
This is a union bound over a description-length-bounded output: [Dwork et al. 2015b](https://arxiv.org/pdf/1506.02629) Theorem 9 and the composition after it (PDF p. 8), and the proof of Blum and Hardt Theorem 3.1 (pp. 6-7). The specific form (10) is our assembly of theirs.

Numbers (ours), n = 10,000, δ = 0.05:

| k | fixed list, (3) | adaptive, reply is one bit (r = 2) | adaptive, exact score (r = n + 1) |
| --- | --- | --- | --- |
| 10 | 0.017 | 0.023 | 0.066 |
| 100 | 0.020 | 0.060 | 0.214 |
| 1,000 | 0.023 | 0.187 | 0.678 |

(k = 10 in the fixed column is 0.0173.) So the adaptive guarantee is of order sqrt(k ln r / n), and only about n/ln r adaptive looks are guaranteed anything. This is an upper bound on the harm, not a prediction of it. Releasing fewer bits is a real defence.

**The harm is attainable** (Blum and Hardt section 5, Theorem 5.1, pp. 10-11). Submit k random label vectors; keep those that score better than chance; submit their coordinate-wise majority. Its holdout accuracy exceeds 1/2 by order sqrt(k/n) (their theorem: loss ≤ 1/2 − Ω(sqrt(k/n)) with probability 2/3), while its true accuracy is 1/2. Only **one** adaptive step is needed. Ours, simulated with n = 10,000: majority of the random vectors (signed by whether each beat 50%) scores on the reused set 53.3% (k = 100), 60.1% (k = 1,000), 78.8% (k = 10,000). Compare a fixed list of 1,000: the best reaches about 51.6%.

**Exception that matters.** If every submission comes from a class fixed in advance with a uniform bound (finite, or finite VC dimension), adaptivity is free: the bound covers all members at once ([Dwork et al. 2015b](https://arxiv.org/pdf/1506.02629), related work, PDF p. 5).

**Defences.**
- A fresh test set per round: n grows linearly with the number of adaptive choices.
- **Ladder** (Blum and Hardt, Fig. 1 and Theorem 3.1, p. 6): report a new score only if it beats the best so far by a step η, rounded to η. Few bits leak, so the error on the *best score so far* is O((ln(kn)/n)^{1/3}) for any number k of adaptive submissions; lower bound Ω(sqrt(ln k / n)) (Theorem 3.3). It does not estimate every submission.
- **Noise and differential privacy** ([Dwork et al. 2015a](https://arxiv.org/pdf/1411.2664), PDF pp. 3-5): empirical averages alone can in general support only about n adaptive queries (order, not exact); answering through a differentially private mechanism supports a number exponential in n (inefficiently, Theorem 1) or about n² efficiently (Theorem 2: n of order sqrt(m) (ln m)^{3/2}/τ^{5/2} for m queries with tolerance τ). With r rounds of adaptivity, O(r ln m/τ²) samples suffice (Theorem 3).
- **Thresholdout / reusable holdout** (Dwork et al. 2015b): answer from the training set, consult the holdout noisily only when the two disagree. Experiment (PDF pp. 20-21): n = d = 10,000, labels independent of features; select k variables using training and holdout correlations: standard holdout reports over 63% accuracy at k = 500, fresh data 50%; Thresholdout reports near 50%. Figure 2.
- **Hardness:** no efficient mechanism can answer more than about n² arbitrary adaptive queries, under cryptographic assumptions ([Hardt and Ullman](https://arxiv.org/pdf/1408.1655); [Steinke and Ullman](https://arxiv.org/pdf/1410.1228)); Blum and Hardt avoid this by asking for less.
- In practice, section 8.5: the worst case needs an analyst who exploits the feedback; observed reuse has been much milder.

**Safe one-sentence statement.** "If the k candidates depend on earlier validation scores, the union bound over k is void; in the worst case the optimism grows like sqrt(k/n), and the guarantee is recovered only by counting every model that could have been submitted."

### 9.2 Dependence
Hoeffding and McDiarmid used independence. Correlated examples (several frames of one video, one patient) give an effective n below the row count. Near-copies across a split: see `contamination`.
### 9.3 Distribution shift
All bounds concern new draws from the same D. Recht et al. (8.4) show small changes of data collection costing more than reuse did. No bound here covers it.
### 9.4 Vacuous bounds
A bound above 1 (for 0-1 loss) says nothing. Parameter counts give this for networks. Norm- and compression-based bounds are often vacuous or move the wrong way with n (8.2).
### 9.5 Expected against conditional
Theorems 4-6 and cross-validation speak of averages over training sets; you have one.
### Open questions
Which property of SGD-trained networks makes them generalise; whether some one-sided uniform argument captures it; why benchmark reuse has been mild; bounds that are both non-vacuous and about the deterministic network actually deployed.

### Check yourself (suggestions)
(a) Use the main theorem in a new setting: you compare 20 prompts on 500 questions; how large a margin over the baseline could be luck? (bound per model sqrt(ln(800)/1000) = 0.082 at δ = 0.05; ours.) (b) A colleague tunes for 200 rounds on the validation set and quotes sqrt(ln(400/δ)/(2n)). What is wrong, and what two repairs? (c) Show that with n^{(i)} identity (7) gives gap zero for a constant algorithm. (d) Leave-one-out versus feature selection before splitting. (e) Model A beats B by 1 point on 400 questions at 90%: standard error of each is 1.5 points; compare paired. (f) Validation loss below training loss: dropout, augmentation, averaging over an epoch, or a leak.

## Appendix material

**A. McDiarmid** (SSBD Lemma 26.4, p. 378; Dwork et al. 2015a Lemma 28, p. 26): X_i independent, changing any one coordinate changes f by at most c, then P(f − Ef ≥ α) ≤ exp(−2α²/(nc²)). Proof idea (standard, not in the sources opened): write f − Ef as a sum of martingale differences E[f | X_1..X_i] − E[f | X_1..X_{i−1}], each confined to an interval of length c, and apply Hoeffding's lemma to each. With c = 1/n: α = sqrt(ln(1/δ)/(2n)). Data-dependent form: Rad(F∘S) also has differences ≤ 1/n, so it may replace its expectation at the price of a further deviation term (SSBD Theorem 26.5 part 2).

**B. Sauer's lemma** (SSBD p. 74). Stronger claim: |H_C| ≤ number of subsets of C that H shatters. Induction on |C|. Y0 = the labellings of c_2..c_m that occur; Y1 = those that occur with both values at c_1. |H_C| = |Y0| + |Y1|. Bound Y0 by subsets not containing c_1, and Y1 (for the subclass of pairs) by subsets that become shattered with c_1 added. Then count: only sets of size ≤ D can be shattered.

**C. No free lunch** (SSBD Theorem 5.1, p. 61; Wolpert and Macready's theorems for optimisation are, SSBD says on p. 66, rather different, so do not credit this statement to them). For any algorithm and any n < |X|/2 there is a D with a perfect labelling function (risk 0) on which, with probability ≥ 1/7, R(A(S)) ≥ 1/8. Idea: on 2n points the unseen half can be labelled any way; average over labellings. So learning needs prior assumptions.

**D. PAC-Bayes** (SSBD Theorem 31.1, p. 416). Prior P over H fixed before S. With probability ≥ 1 − δ, for all distributions Q (which may depend on S): R(Q) ≤ R̂(Q) + sqrt((KL(Q‖P) + ln(n/δ))/(2(n−1))). Proof: for one h Hoeffding bounds E_S e^{2(n−1)Δ(h)²}; change measure from Q to P with Jensen; Markov. It is the description-length idea with a continuous "number of choices": KL(Q‖P) plays ln k.

**E. Adaptive data analysis:** the DP transfer theorem. Informally: if A is differentially private, the query it outputs has empirical average close to its true mean with high probability (Dwork et al. 2015a, PDF p. 5). Privacy is a stability property that composes under adaptive use, unlike the stabilities of section 5 (p. 7).

## 10. Variants table (for the chapter)

| Method | What is counted or bounded | Needs | Gives | Weak point |
| --- | --- | --- | --- | --- |
| Test set | one fixed h | fresh data | sqrt(ln(2/δ)/(2n)) | spends data; once |
| Union bound | k fixed models | list fixed in advance | ln k | useless for infinite H |
| Cross-validation | the procedure | refits | expected error estimate | no simple high-probability bound |
| Rademacher / VC | behaviour on samples | bounded loss | holds for every h | often vacuous for networks |
| Stability | the algorithm's sensitivity | convexity or regulariser | dimension free | expectation; label-blind if uniform |
| PAC-Bayes | KL from a prior | randomised predictor | non-vacuous sometimes | not the deployed network |
| Adaptive mechanisms | information released | control of access | many adaptive queries | noisy answers |

The design a good student proposes first: "hold out data and try as often as you like, the data were never trained on". It fails by 9.1.

## 11. Figures (cropped and checked at 390 px width, in `public/figures/generalisation/`; licences not checked: record URL and "licence unchecked")

1. `random-labels.webp`: two stacked panels. Caption: "Above, training loss on CIFAR10: random labels are fitted as well, only later. Below, test error as a growing share of labels is randomised, with training error zero throughout; the dashed line is guessing. C. Zhang et al., [Understanding deep learning requires rethinking generalization](https://arxiv.org/pdf/1611.03530), 2017, figure 1a and 1c." (Panel letters "(a)", "(c)" are in the image.)
2. `holdout-reuse.webp`: Caption: "Variables chosen with the help of a holdout set, on data whose labels are pure noise. Above, the reused holdout reports 63% accuracy where fresh data give 50%. Below, the holdout accessed through the noisy Thresholdout mechanism stays near the truth. C. Dwork et al., [Generalization in adaptive data analysis and holdout reuse](https://arxiv.org/pdf/1506.02629), 2015, figure 2." Their k = number of variables, not our number of models; n is per set.
3. `bias-variance.webp`: Caption: "Squared bias, variance, their sum and test error against the ridge penalty, ln λ, for 24 Gaussian basis functions and 100 data sets of 25 points. Flexibility increases to the left. C. Bishop, [Pattern recognition and machine learning](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf), figure 3.6, p. 151." The image has red variance, blue bias², magenta sum, black test error (sum plus noise).
4. `double-descent.webp`: Caption: "Test error in percent and coefficient norm for random Fourier features on 10,000 MNIST digits. Both peak where the number of features N (in thousands) equals the number of examples. M. Belkin et al., [Reconciling modern machine learning practice and the bias-variance trade-off](https://arxiv.org/pdf/1812.11118), 2019, figure 2 (part)." Both vertical scales are logarithmic. Their N = our number of features, their n = ours.
5. `new-test-sets.webp`: Caption: "Each point is a model. Accuracy on a newly collected test set (vertical) against the original (horizontal). All fall below the dashed diagonal, but the order is nearly unchanged. B. Recht et al., [Do ImageNet classifiers generalize to ImageNet?](https://arxiv.org/pdf/1902.10811), 2019, figure 1."
6. `network-variance.webp`: Caption: "ResNet34 on CIFAR10, training sets of 25,000. Above, risk, squared bias and variance against width; below, the variance alone, which rises and then falls. Z. Yang et al., [Rethinking bias-variance trade-off for generalization of neural networks](https://arxiv.org/pdf/2002.11328), 2020, figure 2." Width axis logarithmic.

Priority if five: 1, 2, 4, 5, 6 (the old chapters already draw a bias-variance figure).

## 12. What must survive, sources, gaps

### From the existing chapters
The satellites `recipe`, `bias-variance-tradeoff`, `double-descent` keep their pages (the old plan, "A satellite keeps its page"), so their ids, prompts and figures stay there. `regularisation` has no `.mdx` file.

`generalisation.mdx`:
- **Section ids to keep:** `exam`, `noise`, `choose`, `same`, `modern` (titles may change).
- `book/exercises/generalisation.yaml` (`generalisation`): prompt `after: "choose"`: "You try only ten guessing models on the same 100 questions. How high do you expect the best score to be?" answer "About 58 percent...". Recall items point at `noise` (held-out average honest only if model fixed; error falls as 1/sqrt n) and `choose` (three piles). So the coin-toss example must stay in `choose`.
- **Figure:** inline SVG in `choose`, "Expected best accuracy among coin tossing models" (n = 100, 1,000, 10,000). `checks/generalisation.py` asserts its three path strings appear in the mdx. Keep the SVG verbatim or update the check.
- **Code:** `<CodeOnly>` PyTorch snippet in `choose` (seed 0; 100 guessing models on 100 questions; winner tested on 100,000 fresh). The same check runs it. The pseudocode "split the rows once: train, validation, test" in `noise`.
- Examples worth keeping: the B = 20, d = 10 train/new error (formula (2)); the "400 questions, one point" check; "validation loss below training loss".
- `src/graph.ts`: needs `recipe`, `sampling`; links to `evaluation` ("A test score is a sample mean and needs an error bar.") and `pretraining-data` ("Near copies across a split turn a new question into an old one."); source ids `randomlabels`, `recht`, `d2lgeneral`. Keep `<Link id="contamination">` and `<Link id="evaluation">`. Single-pass language-model training (training loss is measured on unseen text if no copies) is in `modern`; keep.

Satellite material the anchor reuses: `recipe` three crossings 4, 5, 15 (mean 8, median 5); its ids `one`, `three`, `loop`, `modern`, `trap`. `bias-variance-tradeoff` ids `crews`, `split`, `which`, `modern` (SVG path strings asserted by its check). `double-descent` ids `peak`, `why` (same). `book/exercises/generalisation.yaml` has prompts for all three; other entries cite a `split` id, leave those pages' ids alone.

### Source ids for `book/sources.json`
Existing: `randomlabels`, `recht`, `d2lgeneral`, `belkin`, `nakkiran` (arXiv 1912.02292), `ridgeless`, `bishop`, `linreg`. Likely new (check for existing ids first): SSBD, ESL, ISLP, Murphy, vc71, valiant84, bartlett-mendelson02, bousquet02, hardt-sgd16, feldman-vondrak19, dwork-stoc15, dwork-holdout, blum-hardt15, hardt-ullman14, steinke-ullman15, nagarajan19, negrea20, dziugaite17, roelofs19, mania19, neal18, yang20, nakkiran-opt.
Folders under `library/papers/`: esl-book, vc71, valiant84, bartlett-mendelson02, bousquet02, hardt-sgd16, feldman-vondrak19, dwork-stoc15, dwork-holdout, blum-hardt15, hardt-ullman14, steinke-ullman15, zhang17, nagarajan19, negrea20, dziugaite17, recht19, roelofs19, mania19, neal18, yang20, belkin-dd, nakkiran19, nakkiran-opt, hastie-ridgeless. Books in `/mnt/data/vault/books/`.

ESL: the live [authors' site](https://hastie.su.domains/ElemStatLearn/) links the free PDF, but every download address returned 404 on 2026-12-29. Opened instead: a [Wayback Machine copy](http://web.archive.org/web/20240901110131/https://hastie.su.domains/ElemStatLearn/printings/ESLII_print12_toc.pdf) of the authors' 12th printing, in `library/papers/esl-book/paper.pdf` (printed page = PDF page − 19). `library/other/bad/esl/esl.pdf` is still the old error page.

### Not opened, partly opened, or unverified
- Not opened: Hoeffding 1963; McDiarmid 1989; Sauer 1972; Shelah 1972; the 1968 VC note; Rogers-Wagner; Devroye-Wagner; Geman et al. 1992; Wolpert; McAllester 1999 (`library/papers/mcallester` is a different paper, on mutual information); Koltchinskii; Vallet, Opper, Duin; Loog et al. (not reopened); Stone 1974 on cross-validation (credit omitted); D2L 3.6.
- Partly: Hastie et al. and Loog results are taken from the `linear` pack. Bousquet-Elisseeff, Hardt-Recht-Singer, Feldman-Vondrák, Hardt-Ullman, Steinke-Ullman, Negrea, Mania, Neal, Nakkiran-opt: theorem statements, abstracts and introductions only, proofs unread. Murphy 5.4 and ISLP 10.8 skimmed.
- Unverified: the CACM 2021 version of Zhang et al.; Feldman-Frostig-Hardt.
- Equations were read from text extraction, not page images.
- Ours: the tables in sections 3 and 9.1, the simulated attack, formula (6), the assembly of (10) and of the constants in (5). A check script should reproduce the attack numbers before they are quoted (numpy `default_rng(0)`, 20 repeats for k ≤ 1,000, 3 for k = 10,000).
