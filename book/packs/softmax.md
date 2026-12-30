# Source pack: `softmax`

"Ours" marks a derivation or example made for this pack. The arguments are elementary: check them in `checks/softmax.py`, credit a published version where one is named, and present none as new. Page numbers are printed pages unless marked "PDF p.".

## 0. Assignment

- Chapter id `softmax`, tier **full** (3,000+ words of prose; all six depth moves). Title "Softmax regression". Question in `src/graph.ts`: "How can a linear classifier choose among several classes?" Gist: "Compute one score per class, normalize their exponentials, and fit with cross-entropy."
- `book/chapter-plans/softmax.md`: "Compare competing class rows and their gradients. InfoNCE supplies temporary classes."
- Graph: needs `logistic`, `cross-entropy`, `matmul`. Needed by `attention`, `bahdanau-attention`, `scaling`, `masks`, `decoding`, `decoder-sampling`, `moe`, `infonce`, `soft-labels`. Graph links: `infonce` ("The other examples of the batch are the wrong classes."), `attention` ("The same shares. Attention uses them to blend values and has no target for them."), `zero-shot` ("A class row computed from a sentence needs no training of its own."), `clip`, `flashattention-backward`.

**The one question that can carry the chapter: why turn K arbitrary scores into probabilities by exponentiating and normalising, and what does that choice commit you to?**

**Order of ideas** (each answers the question the last one raised):
1. One yes/no model per class need not give shares that sum to one. What map from R^K to the simplex should replace it? Rivals: divide by the sum, clip, one-vs-rest sigmoids, argmax.
2. Exponentiate and normalise. Why that map? Four independent routes give it: Boltzmann/Gibbs, maximum entropy, Luce's choice axiom, Gumbel-noise argmax. History sits here.
3. What does it see of the scores? Differences only. → shift invariance, identifiability, log-odds form, K=2 is the sigmoid, class Gaussians give it.
4. How to fit it? Cross-entropy; gradient p − t. → **main result** (log-partition function, convexity, minimisers).
5. What is true at the optimum of the linear model? Moment matching; max entropy dual; existence; what gradient descent does on separable data.
6. How to compute it? Log-sum-exp.
7. What if K is 10^5 to 10^7? Hierarchical, sampled (with the correction), NCE/negative sampling, adaptive.
8. What can the output layer not express? Softmax bottleneck when d < K−1.
9. What does a high share mean, and how do the targets shape the features? Calibration, label smoothing, neural collapse, confidence far from data.
10. Rivals and evidence: squared loss, sigmoid/BCE, sparse maps; limits.

**Main result (candidate).** Let A(s) = log Σ_k e^{s_k}, p = softmax(s), t any distribution on K classes, ℓ(s) = A(s) − t^T s = −Σ t_k log p_k.
(a) ∇A = p, ∇²A = diag(p) − pp^T. It is positive semidefinite, its null space is exactly the multiples of the all-ones vector, and its eigenvalues are at most 1/2.
(b) ℓ(s) = H(t) + KL(t‖p), ∇ℓ = p − t. If every t_k > 0, the minimisers are exactly s = log t + c·1, value H(t). If some t_k = 0 (one-hot included) the infimum H(t) is approached and not attained.
(c) For the linear model s = Wx with X of full column rank, the summed loss is convex; at a minimiser Σ_i (p_ik − t_ik) x_i = 0 for every class k; with one-hot targets a minimiser exists iff no W outside the shift directions ranks every training label weakly first. It is then unique up to adding one common row.
In words: the loss asks for the target probabilities and nothing else; the scores are defined only up to a common offset; the fitted model reproduces the label-weighted feature sums.

## 1. Neighbours: link, do not re-derive

- `logistic` (before): sigmoid, Bernoulli likelihood, pushes, existence iff classes overlap (Albert-Anderson), Cox/Berkson history, calibration (Guo 2017, temperature scaling, Minderer 2021), over-confidence when d/n is not small, proper scoring rules (Gneiting-Raftery), Gaussian derivation. Give the K-class statements and link.
- `entropy`, `cross-entropy`, `kl`, `mle`: definitions. (No chapter file seen for them; link by id.)
- `temperature`: softmax(s/τ), both limits, gradient (p − y)/τ and its norm, CLIP's learned τ. State in one sentence and link.
- `attention`: **already derives softmax as the maximiser of p^T s + H(p) with value log Σ e^{s} (Boyd-Vandenberghe example 3.25), the bound for a winner's weight (needs gap ≥ log(9(N−1)) for 0.9), dilution (Veličković, Hahn), and covers sparsemax.** Cite that identity in one line, link, and use it only as the dual view in (c).
- `infonce`: the optimal score is a log density ratio; the effect of the negative sampler; how much a longer candidate list teaches. Here: give the sampled-softmax correction for a fixed class set and link.
- `soft-labels`, `t-squared`: distillation. Mention only that label smoothing hurts a teacher (evidence below) and link.
- `decoding`, `online-softmax`, `flashattention*`, `clip`, `zero-shot` own generation, tiling and text rows.

## 2. From the old chapter (must survive)

- Section ids `three`, `step`, `read`, `clip` (titles may change). `book/exercises/softmax.yaml` anchors a prediction prompt after `three`: "Double every feature of the photo. The scores become 4, 2 and −2. Does the ranking change, and do the shares?" (ranking stays; shares about 0.88, 0.12, 0.002). Recall items cite `step` ("push on each score is its share minus its target; pushes add to zero") and `clip` ("captions of the batch are the classes; a row is one softmax with the diagonal as answer"). No browser test names the chapter.
- **Example** (verified in `checks/softmax.py`): harbour photo labelled ferry, pier or gull; features x = (2,1); class rows (1,0), (0,1), (−1,1); scores 2, 1, −1; exponentials 7.39, 2.72, 0.37, sum 10.48; p = (0.705, 0.260, 0.035). Label pier: loss −log 0.260 = 1.35; gradient in scores (0.705, −0.740, 0.035). One step η = 0.2 on W: scores become (1.295, 1.740, −1.035), p = (0.376, 0.587, 0.037). Because ‖x‖² = 5, each score moves by −η‖x‖²(p−t) = −(p−t). Surprise: gull's score falls while its share rises. Mixed target (0.7, 0.3, 0): gradient vanishes at p = t, loss 0.61. Untrained loss log 3 = 1.10. ferry/pier ratio e.
- ∇_W ℓ = (p − t) x^T, shape [K,d]; batch `G = transpose(P - T) @ X / B`. Pass logits to `cross_entropy`; applying softmax first runs it twice and trains badly without a warning.
- **Keep this SVG verbatim** (`checks/softmax.py` asserts the bar widths are in the chapter), in `step`:

```
<figure>
<svg viewBox="0 0 390 172" role="img" aria-label="Shares before and after one step on a photo of the pier. Ferry falls from 70.5 to 37.6 percent. Pier rises from 26.0 to 58.7 percent. Gull moves from 3.5 to 3.7 percent.">
<g fontWeight="600"><text x="0" y="18">Label</text><text x="60" y="18">Score</text><text x="140" y="18">Before</text><text x="272" y="18">After</text></g>
<g><text x="0" y="56">ferry</text><text x="0" y="100">pier</text><text x="0" y="144">gull</text><text x="60" y="56">2 → 1.29</text><text x="60" y="100">1 → 1.74</text><text x="52" y="144">−1 → −1.04</text></g>
<g fill="var(--line)"><rect x="140" y="62" width="110" height="10" /><rect x="140" y="106" width="110" height="10" /><rect x="140" y="150" width="110" height="10" /><rect x="272" y="62" width="110" height="10" /><rect x="272" y="106" width="110" height="10" /><rect x="272" y="150" width="110" height="10" /></g>
<g fill="var(--link)"><rect x="140" y="62" width="77.6" height="10" /><rect x="140" y="106" width="28.5" height="10" /><rect x="140" y="150" width="3.9" height="10" /><rect x="272" y="62" width="41.4" height="10" /><rect x="272" y="106" width="64.6" height="10" /><rect x="272" y="150" width="4.0" height="10" /></g>
<text x="140" y="56">70.5%</text><text x="140" y="100">26.0%</text><text x="140" y="144">3.5%</text><text x="272" y="56">37.6%</text><text x="272" y="100">58.7%</text><text x="272" y="144">3.7%</text>
</svg>
<figcaption>One gradient step with learning rate 0.2 on a photo whose true label is pier. The photo and the weights are chosen for the example. The shares are computed.</figcaption>
</figure>
```
- Old reading: Bishop 4.3.4; D2L 4.1; CLIP 2.3. Existing source ids: `bishop`, `d2lsoftmax`, `clip`.

## 3. History and credit

**Statistical mechanics.** The distribution with probability proportional to exp(−energy/temperature) is Boltzmann's and then Gibbs's. [Sharp and Matschinsky 2015](https://www.mdpi.com/1099-4300/17/4/1971) (translation of Boltzmann's 1877 paper, with commentary) say the paper relates the probability of a state to the exponential of its energy scaled by mean kinetic energy, derived for discrete and for continuous energy levels. Boltzmann 1868 is often credited with an earlier form, and Gibbs's 1902 *Elementary Principles* with the general "canonical" ensemble; **neither opened**. Do not credit Boltzmann with "softmax".

**Maximum entropy.** [Jaynes 1957](https://bayes.wustl.edu/etj/articles/theory.1.pdf), Phys. Rev. 106:620-630, turns it around: given only averages ⟨f_r(x)⟩, choose the distribution of largest entropy, which he calls "maximally noncommittal with regard to missing information" (p. 623). Lagrange multipliers give p_i = exp{−[λ_1 f_1(x_i) + … ]}/Z (eqs. 2-9, 2-10), with ⟨f_r⟩ = −∂ log Z/∂λ_r and the variance equal to the second derivative of log Z (eqs. 2-11, 2-14). With energy as f this is the Boltzmann distribution (p. 623).

**Choice theory.** Thurstone 1927 modelled a comparison as each stimulus being perceived with normal noise (probit). Marschak (1960) brought random utility into economics. R. Duncan Luce's *Individual Choice Behavior* (1959) assumed that the ratio P_C(i)/P_C(j) is the same in every choice set C containing i and j, and showed that for positive probabilities this forces strict utilities w_i with P_C(i) = w_i/Σ_{k∈C} w_k. That is softmax with s = log w. All of this from [McFadden's Nobel lecture](https://www.nobelprize.org/uploads/2018/06/mcfadden-lecture.pdf) (reprinted AER 2001), pp. 332-333; **Luce's book, Thurstone and Marschak not opened**.

**Conditional logit.** McFadden, working on a student's study of freeway route choice in the mid 1960s, made the strict utilities depend on measured attributes, P_C(i) = exp V_i / Σ exp V_k, V linear, and fitted it by maximum likelihood (lecture p. 333). The paper is [McFadden 1974](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf), "Conditional logit analysis of qualitative choice behavior", pp. 105-142 of Zarembka (ed.), *Frontiers in Econometrics* (volume published 1974; the Nobel lecture cites it as McFadden 1974a). Nobel prize 2000. The multinomial logistic form as a regression is older than his paper: [Cramer](https://papers.tinbergen.nl/02119.pdf) p. 12-13 credits Cox (1966) and, independently, Theil (1969), and McFadden with the link to discrete choice (Cox and Theil **not opened**).

**Who proved the Gumbel result.** McFadden 1974 p. 111: a non-constructive proof of sufficiency was given by Marschak (1959); the constructive argument is in Luce and Suppes (1965), attributed to E. Holman and A. Marley; McFadden's Lemma 2 gives the converse under conditions. The Nobel lecture (p. 334) credits Marley with sufficiency earlier and independently. Yellott 1977 is usually cited for a sharper converse (choice among three or more options); **not opened**, secondary summaries only.

**The name.** [John S. Bridle, NIPS 2 (presented 1989, published 1990), p. 213](https://proceedings.neurips.cc/paper/1989/file/0336dcbab05b9d5ad24f4333c7658a0e-Paper.pdf): to make network outputs a distribution over classes, use a "Normalised Exponential transformation" Q_j = e^{V_j}/Σ e^{V_k}; "a multi-input generalisation of the logistic", it preserves rank order "and is a differentiable generalisation of the 'winner-take-all' operation of picking the maximum value. For this reason we like to refer to it as soft max." Same page: if values are already positive likelihoods, just normalise them. p. 214: with one-out-of-N targets the derivative before the nonlinearity is output minus target, "softmax output stages and 1-from-N RE scoring are natural partners" (RE = relative entropy); he credits that gradient to his companion chapter, and shows that the criterion equals maximum mutual information training of hidden Markov models (Bahl et al. 1986). The companion chapter (in *Neurocomputing*, Springer, 1990) is the one usually cited for the name; **not opened**. Say Bridle named it, not that he invented the function. Bishop eq. 4.62 (p. 198) calls it the normalised exponential: the name is a soft *argmax*, since it returns weights, not the maximum; the soft maximum is log-sum-exp (ours wording).

## 4. The map and what it cannot see

p_k = e^{s_k}/Σ_j e^{s_j}. Facts (all elementary):
- softmax(s + c·1) = softmax(s). Conversely log p_i − log p_j = s_i − s_j, so p determines s exactly up to that offset. Image of R^K: the open simplex (every p_k > 0).
- K = 2: p_1 = σ(s_1 − s_2). For K classes, fixing s_K = 0 gives "reference class" coding, which is statisticians' multinomial logit with K−1 rows. Keeping K rows is redundant: (w_k + v) for all k gives the same model. An L2 penalty picks the solution with Σ_k w_k = 0 (ours: penalty is minimised over v at v = −mean row). A penalised coefficient then depends on the coding.
- Odds: p_i/p_j = e^{s_i − s_j}, whatever other classes exist (Luce's axiom / IIA).
- Gaussian classes with shared covariance give softmax of a linear function; separate covariances give quadratic scores (Bishop eqs. 4.62-4.63, p. 198, and following).
- Geometry: the class regions are the cells argmax_k (w_k^T x + b_k), convex polytopes; the boundary between i and j is (w_i − w_j)^T x + b_i − b_j = 0.

**The shift can carry other information.** [Grathwohl et al. 2020](https://arxiv.org/pdf/1912.03263) (ICLR, eqs. 4-7) define p(x, y) ∝ exp f(x)[y]; then p(y|x) is the usual softmax and p(x) ∝ Σ_y exp f(x)[y], i.e. energy −log-sum-exp. Cross-entropy never constrains that offset, so a standard classifier's value of it means nothing until trained to (their method adds a loss on log p(x); they report better calibration and out-of-distribution detection, abstract).

### 4.1 Why the exponential: the derivations

**(i) Luce (IIA) ⇒ softmax.** McFadden 1974, eqs. 4-12, pp. 109-110. Axiom 1: P(x|{x,y}) P(y|B) = P(y|{x,y}) P(x|B). With all probabilities positive (Axiom 2), P(y|B)/P(x|B) is the binary odds, so fix a benchmark z, set V(x) = log(p_xz/p_zx), sum to one: P(x|B) = e^{V(x)}/Σ_{y∈B} e^{V(y)}. (His Axiom 3 makes V independent of the benchmark.) In short: ratios independent of the other options force positive weights normalised over the set; exp is only a parametrisation of the positive weight.

**(ii) Gumbel noise.** Lemma 1, p. 111: utilities U_j = V_j + ε_j with ε_j i.i.d. with CDF F(ε) = exp(−e^{−ε}) (he writes "Weibull (Gnedenko, extreme value)"; today: standard Gumbel). Then P(U_i is largest) = e^{V_i}/Σ e^{V_j}. Proof: P_i = ∫ Π_{j≠i} F(ε + V_i − V_j) f(ε) dε, f(ε) = e^{−ε}exp(−e^{−ε}); the integrand is e^{−ε} exp(−e^{−ε} Σ_j e^{V_j − V_i}); substitute u = e^{−ε}: ∫_0^∞ e^{−u S} du = 1/S with S = Σ_j e^{V_j−V_i}. Ours to add: E max_j(V_j + ε_j) = log Σ e^{V_j} + γ_Euler, since the maximum is again Gumbel with location log Σ e^{V_j}. So log-sum-exp is an expected maximum. Lemma 2, p. 112: if the formula holds for all finite choice sets, utilities range over R, and the i.i.d. noise has a "translation complete" CDF G, then G(ε) = exp(−α e^{−ε}). Proof idea: one rival with value v_y + log K must act like K rivals with v_y, so G(v − log K) = G(v)^K. Normal noise gives probit, a different law.
Use: the *Gumbel-max trick*, argmax_j (s_j + g_j) is an exact sample from softmax(s); a temperature on a softmax of s + g gives a differentiable relaxation ([Maddison, Mnih and Teh, Concrete distribution](https://arxiv.org/pdf/1611.00712); **relaxation passage not re-read**).

**(iii) Maximum entropy**: section 3 (Jaynes); the finite-score version is in `attention`.

**What IIA costs: red bus, blue bus.** McFadden 1974 p. 113: two thirds take the car, one third the bus. Add a second bus identical in all respects. One expects car 2/3 and 1/3 split between buses; the axiom forces car 1/2 (computed: scores log 2, 0, 0 give 0.5, 0.25, 0.25). He concludes the model should be limited to alternatives "distinct and weighed independently". He also notes (p. 112) that a new option takes from every old one in proportion, so the model cannot express differential substitution. In a network this bites only for *fixed* scores: scores that depend on the whole input or candidate set can move when a candidate is added. Remedies in econometrics: nested logit, generalised extreme value, mixed logit (lecture pp. 334, 337). For classifiers: duplicate or near-synonym classes split mass, so no single one need look likely (ours).

## 5. Fitting: the log-partition function

### 5.1 Exponential families
[Wainwright and Jordan 2008](https://www.cs.columbia.edu/%7Eblei/fogm/2023F/readings/WainwrightJordan2008.pdf), Foundations and Trends 1: for p_θ(x) ∝ exp⟨θ, φ(x)⟩, A(θ) = log ∫exp⟨θ,φ⟩. Proposition 3.1 (pp. 62-63): ∂A/∂θ_α = E[φ_α], second derivatives are Cov(φ_α, φ_β); A is convex, strictly if the representation is *minimal* (no nonzero a with ⟨a, φ(x)⟩ constant). Proposition 3.2: ∇A is one-to-one iff minimal. Theorem 3.3: in a minimal family the gradient map is onto the interior of the set of realisable means. Softmax is the case x ∈ {1..K}, φ = one-hot, θ = s. It is **not minimal** (a = all ones), which is exactly the shift. Bishop 2.4 writes the multinomial the same way (the softmax function, eq. 2.213).

### 5.2 Proof of the main theorem (ours; standard)
(a) ∂A/∂s_k = e^{s_k}/Σ = p_k; differentiate again: p_k δ_kj − p_k p_j. v^T ∇²A v = Σ p_k v_k² − (Σ p_k v_k)² = Var_{k∼p}(v_k) ≥ 0, zero iff v constant since all p_k > 0. A variable with range max v − min v has variance ≤ (range)²/4 ≤ ‖v‖²/2, so eigenvalues ≤ 1/2 (attained as p → (1/2,1/2,0…), v = (1,−1,0…)). Hence softmax is 1/2-Lipschitz in the 2-norm. [Gao and Pavel 2017](https://arxiv.org/pdf/1704.00805), Proposition 4, prove Lipschitz constant λ for softmax(λs), which is not tight by this factor 2.
(b) ℓ = A(s) − Σ t_k s_k = −Σ t_k log p_k (uses Σt = 1) = H(t) + KL(t‖p). KL ≥ 0 with equality iff p = t, iff s = log t + c. If t_k = 0 for some k, p = t needs p_k = 0: approached as s_k → −∞. For one-hot t_y: ℓ = log(1 + Σ_{j≠y} e^{s_j − s_y}) → 0 only as all margins → ∞. Gradient p − t, entries in [−1, 1], summing to zero; with one-hot target the 1-norm is 2(1 − p_y).
(c) Convex: affine composition of A. Gradient Σ_i (p_i − t_i) x_i^T. Only if: if Δ (rows not all equal) has (Δ_{y_i} − Δ_k)^T x_i ≥ 0 for all i, k, full rank of X makes some inequality strict (if all were equalities, X(Δ_k − Δ_1) = 0, so rows equal); then L(W + τΔ) strictly decreases in τ, so no minimiser. If: on the unit sphere of rows summing to zero, m(Δ) = max_{i,k} (Δ_k − Δ_{y_i})^T x_i > 0, continuous, so ≥ m_0 > 0; each ℓ_i ≥ max_k(s_ik − s_iy) ∨ 0, so L(W) ≥ m_0‖W‖: coercive. Strict convexity on that subspace follows from (a) and full rank. Binary version: Albert and Anderson 1984 (see the `logistic` pack; **not opened**). With penalty (λ/2)‖W‖², λ>0, a unique minimiser always exists. Newton's Hessian is Kd × Kd with blocks Σ_i p_ik(δ_kj − p_ij) x_i x_i^T (Bishop eq. 4.110, p. 210; gradient eq. 4.109, p. 209).
**Moment matching**: at the optimum Σ_i p_ik x_i = Σ_i t_ik x_i. With a bias feature, mean predicted share of class k equals its training frequency.
**Second view, maximum entropy (ours proof; classical duality, Jaynes).** Among all rows q_i on the simplex with Σ_i q_ik x_i = Σ_i t_ik x_i for all k, the fitted p̂ has the largest Σ_i H(q_i): −Σ q_ik log p̂_ik = A(ŝ_i) − q_i^T ŝ_i, and the sum over i depends on q only through the moments, so Σ H(p̂_i) − Σ H(q_i) = Σ KL(q_i‖p̂_i) ≥ 0.
**Population view.** Over arbitrary functions, E[−log q_Y(x)] is minimised at q(x) = P(Y|x), value H(Y|X) (by (b) with t = P(·|x)): log loss is strictly proper ([Gneiting and Raftery 2007](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf), Example 3). A linear or network model reaches the KL-closest member it can express.

### 5.3 Separable data: the scores still grow, the direction settles
[Soudry et al. 2018](https://arxiv.org/pdf/1710.10345) (PDF text in `library/papers/soudry18/`), section 4.1, Theorem 7: on linearly separable multiclass data, gradient descent on softmax cross-entropy with small enough step has w_k(t) = ŵ_k log t + o(log t), ŵ the K-class hard-margin SVM solution (under a solvability condition on the support vectors, their eq. 15). So training past zero error keeps changing confidence while the classifier's direction converges logarithmically slowly. `logistic`/`svm` own the binary case. **Conditions unchecked.**

## 6. Computing it: log-sum-exp

[Blanchard, Higham and Higham](https://arxiv.org/pdf/1909.03469) (IMA J. Numer. Anal. version exists; arXiv read; page numbers PDF):
- Naive exp overflows when s_k exceeds log of the largest float: 11.0 in fp16, 88.7 in fp32 and bfloat16, 710 in fp64 (Table 1.2, p. 3). Underflow in all terms gives log 0.
- Fix: A(s) = a + log Σ e^{s_k − a} with a = max s (eq. 1.3); their recommended Algorithm 4.1 computes 1 + the sum of the other terms with `log1p`; p_k = w_k/(1 + Σ_{others}).
- Rounding analysis: shifted softmax has relative error ‖p − p̂‖_∞/‖p‖_∞ ≤ (n + 2 + 2(s_max − s_min))u + O(u²) (Theorem 4.3), against (n+3)u unshifted when nothing overflows (Theorem 3.3): the shift costs no accuracy in practice. The division-free form p_k = exp(s_k − A(s)), widely used, has a larger bound (Theorems 3.4, 4.4) and was less accurate in fp16 tests (section 5).
- [Murphy, PML](https://probml.github.io/pml-book/book1.html), section 2.5.4: logits (1000, 1001, 1000) give inf, (−1000, −999, −1000) give 0 in fp64; shifting fixes both.
- Loss: compute A(s) − s_y from logits (`log_softmax`, `cross_entropy`); never `log(softmax(s))`. FP16 training needs this; see `loss-scaling`.

## 7. Large K

A full softmax costs O(Kd) per example for scores, normaliser and gradient. Four exits:

| Method | Train cost per example | What you get | Test cost, one class's probability |
| --- | --- | --- | --- |
| full | O(Kd) | the softmax | O(Kd) |
| tree | O(d log K) | exact but different model | O(d log K) |
| adaptive | less than O(Kd) | exact but different model | cheap |
| sampled softmax | O(md) | approximation to full | O(Kd) |
| NCE / negative sampling | O(md) | NCE estimates; NEG does not | O(Kd) |

(Costs ours/[Blanc and Rendle](https://arxiv.org/pdf/1712.00527) section 5.2.)

### 7.1 Factorise the output
P(word) = P(class) P(word | class) is exact as a distribution. [Goodman 2001](https://arxiv.org/pdf/cs/0108006): class factorisation for maximum-entropy language models, speed-ups up to 35× with slightly lower perplexity (abstract). [Morin and Bengio 2005](https://proceedings.mlr.press/r5/morin05a/morin05a.pdf): binary tree (from WordNet) of logistic decisions, about 200× speed-up in training and recognition (abstract). [Mikolov et al. 2013](https://arxiv.org/pdf/1310.4546), section 2.1: with a Huffman tree only about log2 W nodes are evaluated, and frequent words get short codes. [Chen et al. 2015, cited by Blanc and Rendle 5.2] found full softmax perplexity more than 10% better than hierarchical (**not opened**). The tree's choice matters.
[Grave et al. 2017, adaptive softmax](https://arxiv.org/pdf/1609.04309): a head cluster of frequent words plus tail clusters with smaller projections, cluster sizes chosen by dynamic programming to minimise measured GPU time. Table 1 (Text8, 44k vocabulary, 5 epochs; perplexity, minutes): full 144, 83; sampling 166, 41; HSM frequency 166, 34; HSM similarity 155, 41; adaptive 147, 30. Table 3 (Europarl German, 143k): full 42, 802 min; sampling 45, 262; adaptive 40, 110. Table 2: One Billion Word (~800k) 43.9 with LSTM-2048, 39.8 with two layers.

### 7.2 Sampled softmax and its correction
Idea ([Bengio and Senécal 2003](https://proceedings.mlr.press/r4/bengio03a/bengio03a.pdf), 2008; importance sampling): compute the softmax over the true class plus m negatives drawn with probability q. [Blanc and Rendle 2018](https://arxiv.org/pdf/1712.00527), section 2.2, eqs. 2-3: each sampled negative j gets adjusted logit o_j − ln(m q_j), the positive stays o_y; take cross-entropy over the m+1. Without the correction, frequent negatives are counted too often. [Jean et al. 2015](https://arxiv.org/pdf/1412.2007) use the same correction −log Q to train translation with very large target vocabularies.
**Bias.** The normaliser estimate Σ e^{o_j}/(m q_j) is unbiased for the negative part of Z, but the loss takes its logarithm and the gradient a ratio, so both are biased for finite m (Jensen). Theorem 2.1 of Blanc and Rendle: the sampled gradient is an unbiased estimator of the full gradient **iff** q_i ∝ exp(o_i). Sufficiency (ours, one line): with q_j = e^{o_j}/Z_− over the negatives, Z_− = Σ_{j≠y} e^{o_j}, every corrected negative equals log(Z_−/m), so the sampled normaliser is exactly e^{o_y} + Z_−, p'_y = p_y, and the expected push on negative j is m q_j (1−p_y)/m = p_j. Sampling from the softmax itself costs O(K), which is the point; they use kernel approximations.
Ours example (ferry, label pier, m=1, exact expectation over the one negative): expected gradient for uniform q = (0.422, −0.529, 0.107); for q ∝ exp over the negatives = (0.705, −0.741, 0.035) = the full gradient.
Evidence (their Fig. 4): uniform sampling converges as fast as softmax sampling but to a much worse loss; on Penn Treebank with m = 80 perplexity is around 2000 for uniform against about 100 for softmax sampling (read from plot). Fig. 3 and section 4: with enough samples the bias goes and more do not help.
**In-batch negatives** sample classes by their frequency in the data; [Yi et al. 2019](https://storage.googleapis.com/gweb-research2023-media/pubtools/5716.pdf) (two-tower recommenders) correct with s^c(x,y) = s(x,y) − log p_y and estimate p_y from the stream; deployed at YouTube.

### 7.3 NCE and negative sampling
[Gutmann and Hyvärinen 2012](https://jmlr.org/papers/volume13/gutmann12a/gutmann12a.pdf) (conference 2010): fit an unnormalised model by logistic classification of data against k noise samples per point; consistent (Theorem 2 under conditions), normaliser learned as a parameter. Binary logit: s(w) − log(k q(w)). [Mnih and Teh 2012](https://arxiv.org/pdf/1206.6426): applied to language models. [Mikolov 2013](https://arxiv.org/pdf/1310.4546) negative sampling (section 2.2): drop the log(k q) term; k = 5-20 for small data, 2-5 large; noise = unigram^{3/4}. It does **not** estimate the softmax probabilities (their words: the property is not important for word vectors). Table 1: NEG-15 total analogy accuracy 61%, HS-Huffman 47%, NCE-5 53% without subsampling.
[Ma and Collins 2018](https://arxiv.org/pdf/1809.01812): conditional NCE comes in a binary version and a ranking version (softmax over true + noise). Ranking is consistent under weaker assumptions; binary needs a normaliser that does not depend on x. [Jozefowicz et al. 2016](https://arxiv.org/pdf/1602.02410), section 3.1: writes importance sampling as the multiclass twin of NCE and reports it "quite effective" on One Billion Word.

## 8. The softmax bottleneck

Scores are s = Wh with h ∈ R^d, W ∈ R^{K×d}. Over all inputs, the logits lie in a d-dimensional subspace (affine with a bias), so log p lies in that subspace shifted along the all-ones direction minus the scalar A.
**Theorem** ([Yang, Dai, Salakhutdinov, Cohen 2018](https://arxiv.org/pdf/1711.03953), ICLR, pp. 2-3). Let A be the N×K matrix of true log probabilities for N contexts. Any A' with softmax(A') = P* differs from A by a constant in each row, and such shifts change rank by at most 1. Even a universal encoder can match P* on all contexts iff d ≥ min rank(A'); so if d < rank(A) − 1 no parameters match (Corollary 1). When d ≥ K−1 there is no restriction (ours: K−1 free differences).
Their fix, *mixture of softmaxes* (p. 4): p = Σ_k π_k(c) softmax(W h_k(c)); log of a mixture is not low rank. Evidence: empirical rank of log-probability matrix on Penn Treebank (K = 10,000): softmax 400 (= embedding size), mixture of contexts 280, MoS 9,981 (Table 6, p. 8). Ablation without finetuning (Table 5, p. 7), test perplexity PTB / WikiText-2: MoS 55.97 / 63.33; softmax AWD-LSTM 58.95 / 65.40. Caveats: the hypothesis that language has high-rank A is stated as unprovable by the authors (section 2.2); MoS also adds computation. [Kanai et al. 2018, sigsoftmax](https://arxiv.org/pdf/1805.10829): replaces exp with exp·sigmoid, escaping the subspace.
**Geometry** ([Demeter, Kimmel, Downey 2020](https://aclanthology.org/2020.acl-main.198.pdf), ACL, Theorem 1; no bias term): if a class's row lies inside the convex hull of the other rows, its probability is bounded by that of at least one hull class, so it can never be the argmax. One line (ours): w_y = Σ λ_j w_j gives s_y = Σ λ_j s_j ≤ max_j s_j.
Smallest example (ours): d=1, rows −1, 0, 1: the middle class gets 1/(1 + 2cosh x) ≤ 1/3 for every x.
**Against it** ([Grivas, Bogoychev, Lopez 2022](https://arxiv.org/pdf/2203.06462)): the number of rankings a rank-d softmax can produce is limited (Cover 1967, their section and Tables 2-3), but in practice, over 7 language models and 143 translation models, only 13 translation models had any unargmaxable token (none of the language models), 427 unique tokens, noisy and infrequent; "unlikely to impact model quality" (abstract, section 4). d was 256-1024.
**Side effect** ([Finlayson, Ren, Swayamdipta 2024](https://arxiv.org/pdf/2403.09539)): because outputs lie in a low-dimensional subspace, about d full output vectors from an API span it; they estimate gpt-3.5-turbo's embedding size at about 4096 (abstract).

## 9. What the shares mean, and what targets do to features

**A share is relative.** It compares listed classes only. A cloud photo still gets shares summing to one. Calibration and temperature scaling: `logistic` owns them.

**Far from the data.** [Hein, Andriushchenko, Bitterwolf 2019](https://arxiv.org/pdf/1812.05720), CVPR: a ReLU network is piecewise affine; if the linear part on each region has no identical rows, then for almost every x and every ε there is α with confidence of some class at αx ≥ 1 − ε, and it tends to 1 as α → ∞ (Theorem 3.1, p. 3). Temperature rescaling cannot fix this (same page). RBF networks instead tend to uniform (Theorem 3.2). Their training remedy (ACET) on MNIST-trained models: mean maximum confidence on noise falls from 0.463 (plain) to 0.100 with test error 0.51% → 0.66% (Table 1; on adversarial noise 1.000 → 0.162). Domain [0,1]^d is bounded, so the theorem does not apply literally to images (their p. 4).

**Label smoothing.** [Szegedy et al. 2016](https://arxiv.org/pdf/1512.00567), section 7: target t = (1−ε)·one-hot + ε/K. Motivation: with hard targets the optimum wants an infinite margin, which "may result in over-fitting" and reduces adaptability. K=1000, ε=0.1: about 0.2% absolute gain in ImageNet top-1 and top-5. By theorem (b) the optimum is now finite (ours): z_y − z_k = log((1 − ε + ε/K)/(ε/K)) = 9.105 for these values.
[Müller, Kornblith, Hinton 2019](https://arxiv.org/pdf/1906.02629): penultimate features form tighter, equidistant clusters (Fig. 1); accuracy similar (CIFAR-10 AlexNet 86.8 vs 86.7; CIFAR-100 ResNet-56 72.1 vs 72.7; ImageNet Inception-v4 80.9 both, Table 2). Calibration (Table 3, ECE none / temperature scaling / smoothing): CIFAR-100 ResNet-56 0.150 / 0.021 / 0.024; ImageNet 0.071 / 0.022 / 0.035; EN-DE Transformer 0.056 / 0.018 / 0.019. **But** distillation suffers: MNIST teacher with smoothing improves to 0.59% error, yet its student gets 0.91% against 0.74% from a dropout-trained teacher (section 4). Translation BLEU improved while NLL got worse.

**Neural collapse.** [Papyan, Han, Donoho 2020](https://arxiv.org/pdf/2008.08186) (PNAS): measured on three architectures and seven datasets, training past zero error: (1) within-class variation of last-layer features → 0; (2) centred class means → vertices of a simplex equiangular tight frame (equal norms, pairwise cosine −1/(K−1)); (3) classifier rows align with the means; (4) decision = nearest class mean. Note the rows then sum to zero.
Theory in the *unconstrained features* model (features free variables, L2 penalties on W, H, bias): [Zhu et al. 2021](https://arxiv.org/pdf/2105.02375), Theorem 3.1: if d ≥ K and classes balanced, every global minimiser of penalised cross-entropy is a simplex ETF with collapsed features; Theorem 3.2 (d > K): all other critical points are strict saddles. It says nothing about which features a real encoder can reach, or about test data; imbalance breaks the symmetry.

## 10. Rivals

- **Divide by the sum**: fails for negative scores; not shift invariant; explodes near sum zero. **argmax**: zero gradient almost everywhere.
- **K independent sigmoids** (binary cross-entropy): right when several labels can be true. Even on single-label ImageNet it helps: [Beyer et al. 2020](https://arxiv.org/pdf/2006.07159), Table 2 (ResNet-50 top-1, softmax → sigmoid at equal length): 76.0 → 76.3 at 90 epochs, 76.9 → 77.8 at 270; attributed to multiple objects per image. `siglip` owns the image-text version.
- **Squared error.** [Hui and Belkin 2021](https://arxiv.org/pdf/2006.07322) (ICLR): with the same architectures and hyper-parameters, square loss on raw outputs (no softmax) did as well or better on most NLP and speech tasks; cross-entropy slightly ahead in vision; less seed variance; but for ≥42 classes they need loss rescaling (section 5). So cross-entropy's empirical lead is weaker than folklore; its case is probabilities and likelihood.
- **Sparse maps** (sparsemax, α-entmax) give exact zeros; see `attention`. [Blondel, Martins, Niculae 2020](https://arxiv.org/pdf/1901.02324), Fenchel-Young losses: each entropy regulariser Ω yields a prediction map argmax p^Ts − Ω(p) and a matching convex loss with gradient p − t; Shannon gives softmax and log loss; the logistic loss has **no separation margin** (some losses, such as the multiclass hinge and sparsemax, do; section 5). This is the general statement behind "p − t".

## 11. Classes computed from data (`clip` section)

Rows of W need not be free parameters. CLIP makes the row for a class the text encoder's output for "a photo of a {label}"; in training, a batch of B pairs gives B×B scores, row i has target i, and columns likewise ([Radford et al. 2021](https://arxiv.org/pdf/2103.00020), section 2.3, figure 3). Language models: fixed classes, features from a deep network; [Press and Wolf 2017](https://arxiv.org/pdf/1608.05859) tie W to the input embedding, fewer parameters and lower perplexity (abstract). Attention: classes are tokens, rows are keys, no target.

## 12. Figures

In `public/figures/softmax/`. Licences not checked: record URL and "licence unchecked" in `book/reviews/softmax.md`. Embed as `<figure><img src="figures/softmax/NAME.webp" alt="..." /><figcaption>...</figcaption></figure>`. Keep the ferry SVG too. Priority 1-5.

1. `unargmaxable.webp`: left, the plane of two features split into regions of classes 1, 2, 3 (class 4 has none); right, four probability surfaces, the fourth (boxed) always low. Caption: "Four classes, two features. Class 4's weight row lies inside the triangle of the others, so no input makes it the most probable. Grivas, Bogoychev and Lopez, [Low-rank softmax can have unargmaxable classes](https://arxiv.org/pdf/2203.06462), figure 1, PDF p. 1." Section 8.
2. `sampled-softmax-bias.webp`: three loss curves against epoch (Penn Treebank perplexity on a log axis, two YouTube datasets cross-entropy). Red: uniform negatives; blue: softmax sampling; green: quadratic kernel. Caption: "Sampling negatives uniformly levels off far above softmax sampling, although each curve flattens at a similar speed. Blanc and Rendle, [Adaptive sampled softmax with kernel based sampling](https://arxiv.org/pdf/1712.00527), figure 4, PDF p. 7." Note m = 80, 80, 160.
3. `label-smoothing.webp`: 2 rows (CIFAR-10 AlexNet, CIFAR-100 ResNet-56), 4 columns (train and validation, without and with smoothing) of 2D projections for three classes. Caption: "Penultimate-layer features of three classes. With label smoothing (right) each training cluster tightens toward a corner of a triangle. Axis scales differ. Müller, Kornblith and Hinton, [When does label smoothing help?](https://arxiv.org/pdf/1906.02629), figure 1, top two rows."
4. `neural-collapse.webp`: four 3D snapshots in reading order (epochs 2, 16, 65, 350): small dots are features, blue sticks class means, red sticks classifier rows, green balls ideal simplex. Caption: "VGG13 on CIFAR-10, three classes, rotated for display. By the last snapshot features have collapsed onto their means, and means and classifier rows form the same symmetric simplex. Papyan, Han and Donoho, [Prevalence of neural collapse](https://arxiv.org/pdf/2008.08186), figure 1, panels rearranged into a grid." Epochs from the paper's footnote.
5. `relu-regions.webp`: the plane split into coloured linear regions of a two-hidden-layer ReLU net. Caption: "A ReLU network is affine on each region, and the outer regions run to infinity, where scores grow without bound along most rays. Hein, Andriushchenko and Bitterwolf, [Why ReLU networks yield high-confidence predictions far away](https://arxiv.org/pdf/1812.05720), figure 1, p. 3."

## 13. Check-yourself ideas

(1) Add 100 to all scores: p, loss, naive fp32 exp? (same, same, overflow: 100 > 88.7.) (2) Two identical class rows for the correct class: loss with one label? (each gets at most half; loss on one ≥ log 2.) (3) Negatives drawn by word frequency, no correction: what happens to frequent words' learned scores? (pushed down; the fit learns s − log q up to a constant.) (4) K = 50,000, d = 768: any distribution possible? (no.) (5) Smoothed target, K = 10, ε = 0.1: optimal margin? (log(0.91/0.01) = 4.51.)

## 14. Source files

Add each cited work to `book/sources.json`. PDFs are in `library/papers/<folder>/`, one folder per source, named by author and year or topic.

## 15. Not opened or not verified

- Not opened: Boltzmann 1868; Gibbs 1902; Thurstone 1927; Luce 1959; Luce-Suppes 1965; Marschak 1959/60; Yellott 1977; Cox 1966; Theil 1969; Bridle's *Neurocomputing* chapter; Albert-Anderson 1984; Chen et al. 2015; Cover 1967.
- Gutmann-Hyvärinen, Mnih-Teh, Radford and Gneiting links were not re-fetched: confirm the URLs.
- Read only abstract or the cited passage: Goodman, Morin, Jean, Yi, Press-Wolf, Kanai, Finlayson, Blondel, Hui-Belkin, Bengio-Senécal (not quoted beyond the method).
- Proofs of Soudry, Zhu, Hein, Demeter and Blanc-Rendle not checked (the two one-line arguments above are ours).
