# Source pack: `sgd` (stochastic gradient descent, with `momentum` and `decay`)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard. Page numbers are printed pages unless marked "PDF p.". PDFs are under `library/papers/<folder>/paper.pdf` (section 16).

## 0. Assignment

- Anchor chapter. `src/graph.ts`: title "Gradient descent and SGD", question "How can a model improve without evaluating the entire dataset each step?", idea "SGD updates parameters using a gradient estimated from a sampled batch." Needs `gradients`, `sampling`.
- Covers the graph ids `momentum` (needs `sgd`) and `decay` (learning-rate decay, needs `sgd`, `warmup`). `decay` is **not** weight decay.
- `adam` is a separate anchor and covers `adamw` and `warmup`. **Stop where coordinate scales begin**: end by saying one step size serves all coordinates, and link.

### The entry, corrected

**Essence (unchanged).** A sampled gradient is right on average and costs B examples in place of n. The step size then sets both the speed of progress and the level at which noise stops it, so a training schedule is a way of trading one against the other.

**Question.** The student can descend a full gradient, but cannot say why a noisy one suffices, where it stalls, or what batch size and decay do.

**Main result** (full statement in section 4). L-smooth, μ-strongly convex f, conditionally unbiased gradients with variance at most σ²/B, constant 0 < η ≤ 1/L:
E[f(w_k) − f*] ≤ ηLσ²/(2μB) + (1 − ημ)^k (f(w_0) − f* − ηLσ²/(2μB)).

Where the sources or the computation disagree with `book/chapter-plans/sgd.md`:

1. **Momentum.** "With noise handled, the remaining cost is conditioning" is wrong as a bridge. Momentum does not handle noise: with small steps it raises the noise floor as a step of η/(1−β) would (section 8.4). The √κ speed-up is a statement about noiseless quadratics.
2. **"The floor is about half the bound"** holds for small η only. On the quadratic the ratio is 1/(2 − η), so the bound is exact at η = 1/L (section 4.3).
3. **"n log(1/ε) against 1/ε"** drops the condition number and the noise. Say which constants are hidden (section 7).
4. **Linear scaling.** The cap η ≤ 1/L ends it in theory. Experiments do not support one universal rule: `shallue19` p. 28 found no reliable support for any heuristic (section 6.3).
5. **1/k steps** give O(1/k) only if the constant exceeds 1/μ (section 5.1).
6. **Notation clash.** In `bcn18`, μ is an angle constant and c is strong convexity. Our μ is their c.
7. The Murphy page numbers in the entry are PDF pages. Printed: 8.2.4 p. 287; 8.4 pp. 292-298.

### Order of ideas

1. History; full gradient costs n per step.
2. A batch gradient is unbiased with variance σ²/B.
3. One noisy step: gain linear in η, loss quadratic in η. → Core statement.
4. Unroll: geometric approach to a floor. Exact quadratic.
5. The floor is proportional to η, so decay it.
6. The floor depends on η/B, so scale with B, until the cap.
7. Is this cheaper than full gradients?
8. Momentum.
9. Nonconvex objectives.
10. Evidence. 11. Limits.

### Neighbours own these: give the result needed, then link

| Chapter | Owns |
| --- | --- |
| `gradients` | gradient, norms, **the descent lemma** |
| `curvature` | Hessian, conditioning, zigzag, Newton |
| `linear` | gradient descent on least squares, its exact iteration, implicit bias, early stopping |
| `sampling`, `variance` | means, variances of averages |
| `accumulation` | microbatches |
| `adam` | coordinate scales, preconditioning, AdamW, warmup, clipping by coordinate, Adam's convergence dispute |
| `ridge` | weight decay as a penalty |
| `generalisation` | held-out data, implicit regularisation in general |

### What must survive from an old chapter

Nothing. There is no `sgd`, `momentum` or `decay` mdx file in `book/chapters`, and no match in `book/exercises/sgd.yaml`. `src/graph.ts` links: `boosting`→`sgd` ("Boosting is descent on the predictions, with a tree that carries each step to new inputs.") and `state-space-models`→`momentum` ("A leaky running sum with a fixed share kept per step."). If the chapter replaces `momentum` and `decay`, keep their ids reachable.

### Notation

`book/notation.md`: B is the physical batch size. Here: n training examples; w ∈ R^d; f the objective, f* its minimum, w* a minimiser; g_k the stochastic gradient; η or η_k step size; L smoothness; μ strong convexity; κ = L/μ; σ² the per-example gradient variance summed over coordinates; β momentum coefficient; k step index, starting at w_0. Define each at first use. `gradients.md` calls the smoothness constant M: use L here and say it is the same constant.

## 1. History and credit

- **1847, Cauchy**: gradient descent (cited as the origin by [Kidambi et al.](https://arxiv.org/pdf/1803.05591) p. 2; `gradients` owns it).
- **1951, Robbins and Monro**, [A stochastic approximation method](https://www.columbia.edu/~ww2040/8100F16/RM51.pdf), Ann. Math. Stat. 22:400-407. The problem is not minimisation: find the root θ of M(x) = α when an experiment at level x returns only a random Y with mean M(x). Iteration x_{n+1} = x_n + a_n(α − y_n), with positive a_n, Σa_n² < ∞ and, in their theorem's "type 1/n" case, a_n of order 1/n. Y is bounded and M is monotone enough. Conclusion: E(x_n − θ)² → 0, hence convergence in probability (pp. 401-404). They claim no optimality (p. 401). With M the derivative of f and α = 0 this is SGD. [`bcn18`](https://arxiv.org/pdf/1606.04838) p. 16 notes it was proposed "not as a gradient method, but as a Markov chain".
- **1952, Kiefer and Wolfowitz**: the same idea for maximising, with finite differences. Not opened; omit or mark unverified.
- **1958-1960, perceptron and LMS.** Rosenblatt's perceptron and Widrow and Hoff's least-mean-squares rule update from one example at a time. LMS is SGD with B = 1 on squared loss, also called the delta or Widrow-Hoff rule ([Murphy](https://probml.github.io/pml-book/book1.html) section 8.4.2, p. 294). Originals not opened. Perceptron convergence analysis: Novikoff 1962 (`bcn18` p. 39, inset on regret).
- **1964, Polyak**: the heavy ball, the momentum method (cited by [Sutskever et al.](https://proceedings.mlr.press/v28/sutskever13.pdf) p. 2 and `bcn18` p. 69; original not opened). **1983, Nesterov**: accelerated gradient (same pages).
- **1988-1992, iterate averaging**: Ruppert 1988; Polyak and Juditsky 1992 (`bcn18` p. 49, Murphy p. 297).
- **2007/2008, the large-scale argument.** [Bottou and Bousquet](https://proceedings.neurips.cc/paper/2007/file/0d3180d672e08b4c5312dcdafdf6ef36-Paper.pdf), "The tradeoffs of large scale learning". Excess error = approximation + estimation + **optimisation** error (pp. 2-3). When computing time, not data, is the limit, a poor optimiser that reads more examples can generalise better. Table 2 (p. 7), time to reach excess error ε: gradient descent O((d²κ/ε^{1/α}) log²(1/ε)), SGD O(dνκ²/ε), where α ∈ [1/2, 1] is the statistical rate and ν a noise constant. SGD is the worst optimiser and needs the least time to a given test error among first-order methods when data are plentiful.
- **2013, Sutskever, Martens, Dahl, Hinton**: momentum with a slowly increasing coefficient and good initialisation trains deep and recurrent networks that had seemed to need second-order methods (p. 1).
- **2017, large batches**: [Goyal et al.](https://arxiv.org/pdf/1706.02677) trained ResNet-50 in one hour with B = 8192; linear scaling was used earlier by Krizhevsky (their p. 3).

Do not claim: that Robbins and Monro invented SGD for neural networks; that they required Σa_n = ∞ and Σa_n² < ∞ for minimisation in the modern form (their setting is root finding).

## 2. Unbiased gradient estimates

**Objective.** Finite sum f(w) = (1/n) Σ_i ℓ_i(w), or expected risk f(w) = E_z ℓ(w; z).
**Estimator.** g = (1/B) Σ_{b=1}^B ∇ℓ(w; z_b).

**With independent draws** (standard): E g = ∇f(w) and E‖g − ∇f(w)‖² = σ²(w)/B, where σ²(w) = E‖∇ℓ(w; z) − ∇f(w)‖². Proof: the B deviations are independent with mean zero, so cross terms vanish. The standard deviation falls only as 1/√B: 100 times the examples for a tenth of the noise.

**Without replacement from n examples** (standard; checked numerically, ours): E g = ∇f and variance (σ²/B)·(n − B)/(n − 1), zero at B = n. Check: n = 10 values 0..9, B = 4: 1.375 against 2.0625 with replacement.

**Reshuffling is different.** Practice shuffles once per epoch and walks through the data. Then, within an epoch, the gradient at w_k is **not** conditionally unbiased, because w_k depends on which examples were already used ([Mishchenko, Khaled, Richtárik](https://arxiv.org/pdf/2006.05988), p. 2). The theorem of section 4 does not cover it. Separate analyses do (their Theorem 1, p. 6: for strongly convex component losses and step ≤ 1/L, the iterates approach a neighbourhood whose size depends on a "shuffling variance" of order ηn‖·‖² at the solution). Goyal, Remark 4 (p. 5): shuffle once per epoch across all workers.

**Redundancy.** If the data is ten copies of one set, the full gradient costs ten times more and the batch gradient has the same distribution (`bcn18` p. 17; Murphy p. 293).

**A first look** (`bcn18` Example 3.1, p. 17, after Bertsekas): each ℓ_i is a parabola with minimiser in [−1, 1]. Far to the left, every example's gradient points right, so any one example suffices. Near w*, examples disagree and progress stops. This is the whole chapter in one picture: signal against noise.

## 3. One noisy step

**The descent lemma** is proved in <Link id="gradients" />: if ∇f is L-Lipschitz then f(w + Δ) ≤ f(w) + ∇f(w)ᵀΔ + (L/2)‖Δ‖². State it and link; do not reprove.

Put Δ = −ηg and take the expectation over the batch, given w. Since E g = ∇f and E‖g‖² = ‖∇f‖² + E‖g − ∇f‖²:

E f(w − ηg) − f(w) ≤ −η(1 − Lη/2)‖∇f(w)‖² + Lη²σ²/(2B).  (A)

(`bcn18` Lemma 4.2 and Lemma 4.4, pp. 23-24.) The first term is progress, linear in η. The second is noise, quadratic in η and independent of how close to the solution we are. So small steps always win on average while ∇f ≠ 0, and near the solution the second term dominates.

> **Core statement (suggested).** **The noise floor.** With a constant step η, SGD approaches the minimum geometrically at rate 1 − ημ and then stops improving at an error proportional to ησ²/B.

## 4. Convergence and the noise floor

### 4.1 Assumptions

(a) f differentiable on R^d with L-Lipschitz gradient. (b) f μ-strongly convex: f(v) ≥ f(w) + ∇f(w)ᵀ(v − w) + (μ/2)‖v − w‖². So w* exists and μ ≤ L. (c) Given the past, E[g_k | w_k] = ∇f(w_k). (d) E[‖g_k − ∇f(w_k)‖² | w_k] ≤ σ²/B, with σ² one constant for all w.

### 4.2 Theorem and complete proof

**Theorem.** Under (a)-(d), with constant 0 < η ≤ 1/L and F = ηLσ²/(2μB),
E[f(w_k) − f*] ≤ F + (1 − ημ)^k (f(w_0) − f* − F) ≤ (1 − ημ)^k (f(w_0) − f*) + F.

**Proof.** Step 1. Strong convexity gives ‖∇f(w)‖² ≥ 2μ(f(w) − f*). Minimise both sides of (b) over v: the left side gives f*, the right side is smallest at v = w − ∇f(w)/μ, giving f(w) − ‖∇f(w)‖²/(2μ).
Step 2. In (A), η ≤ 1/L gives 1 − Lη/2 ≥ 1/2, so the progress term is at most −(η/2)‖∇f‖² ≤ −ημ(f(w_k) − f*).
Step 3. Let e_k = E[f(w_k) − f*]. Take total expectation: e_{k+1} ≤ (1 − ημ) e_k + Lη²σ²/(2B).
Step 4. F is the fixed point of this recursion, since ημF = Lη²σ²/(2B). So e_{k+1} − F ≤ (1 − ημ)(e_k − F). Now 0 ≤ 1 − ημ < 1 because ημ ≤ μ/L ≤ 1. Apply k times. ∎

**Check against `bcn18` Theorem 4.6** (pp. 26-27). They assume L-smoothness; c-strong convexity; ∇Fᵀ E g ≥ μ‖∇F‖², ‖E g‖ ≤ μ_G‖∇F‖, variance ≤ M + M_V‖∇F‖²; M_G = M_V + μ_G²; step ≤ μ/(LM_G). Their bound: E[F(w_k) − F*] ≤ ᾱLM/(2cμ) + (1 − ᾱcμ)^{k−1}(F(w_1) − F* − ᾱLM/(2cμ)). Under (c)-(d): μ = μ_G = 1, M_V = 0, so M_G = 1, M = σ²/B, c = our μ. The step condition is ᾱ ≤ 1/L. It is our bound with their w_1 as our w_0. The algebra in the entry is right.

**Proof idea for the prose.** A contraction plus a constant has a fixed point; the constant is what noise adds per step, the contraction rate is what a step removes.

**What the theorem says.** σ = 0 recovers linear convergence of gradient descent. Smaller η lowers the floor and slows the approach. The floor grows with κ = L/μ.

**The variance assumption is restrictive.** On least squares, g = x(xᵀw − y), whose variance grows with ‖w − w*‖², so (d) cannot hold over all of R^d. The general assumption is E‖g‖² ≤ σ²/B + M_G‖∇f‖² with M_G ≥ 1. The same proof then needs η ≤ 1/(LM_G) and gives the same floor (`bcn18` Assumption 4.3 and eq. 4.9, p. 24). Put this beside the theorem. If σ² = 0 while M_G > 1 (every example fits exactly at w*, the interpolation case), convergence is linear with a constant step; compare Murphy p. 296.

### 4.3 The one-dimensional quadratic, solved exactly (ours)

Estimate a mean: ℓ(w; z) = (w − z)²/2, E z = 0, Var z = σ². Then f(w) = w²/2 + σ²/2, L = μ = 1, f − f* = w²/2, and a batch gradient is g = w − z̄ with Var z̄ = σ²/B. All assumptions hold with equality.

w_{k+1} = (1 − η)w_k + η z̄_k, so E w_{k+1}² = (1 − η)² E w_k² + η²σ²/B, and

E[f(w_k) − f*] = (1/2)[(1 − η)^{2k} w_0² + η²σ²/B · (1 − (1 − η)^{2k})/(1 − (1 − η)²)].

Floor: **ησ²/(2B(2 − η))**, against the bound ησ²/(2B). Ratio 1/(2 − η): one half for small η, one at η = 1. It exists only for 0 < η < 2. The exact rate is (1 − η)² per step, faster than the bound's 1 − η.

Floors with σ² = 1, B = 1:

| η | exact floor | bound | ratio |
| --- | --- | --- | --- |
| 0.01 | 0.00251 | 0.005 | 0.503 |
| 0.1 | 0.0263 | 0.05 | 0.526 |
| 0.5 | 0.167 | 0.25 | 0.667 |
| 1.0 | 0.5 | 0.5 | 1 |

Trajectory with η = 0.1, w_0 = 3 (simulation: 400,000 runs):

| k | exact | simulated | bound |
| --- | --- | --- | --- |
| 0 | 4.500 | 4.500 | 4.500 |
| 1 | 3.650 | 3.650 | 4.055 |
| 10 | 0.570 | 0.570 | 1.602 |
| 20 | 0.0924 | 0.0924 | 0.591 |
| 50 | 0.0264 | 0.0265 | 0.0729 |
| 100 | 0.0263 | 0.0262 | 0.0501 |

The iterate does not settle: it keeps fluctuating with standard deviation σ√(η/(2 − η)) = 0.229 for η = 0.1.

### 4.4 Without strong convexity

[Shalev-Shwartz and Ben-David](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning), chapter 14. **Theorem 14.8** (p. 192): f convex, ‖w*‖ ≤ R (their B), ‖g_k‖ ≤ ρ always, η = R/(ρ√T), start at 0: the **average** iterate has E f(w̄) − f* ≤ Rρ/√T. No smoothness. **Theorem 14.11** (p. 195): f λ-strongly convex, E‖g‖² ≤ ρ², η_t = 1/(λt), with projection: E f(w̄) − f* ≤ ρ²(1 + log T)/(2λT). The bounded-gradient assumption needs the projection onto a bounded set, since a strongly convex gradient is unbounded on R^d.

## 5. Step-size decay

The floor is proportional to η, so lower η once progress stalls.

### 5.1 Diminishing steps

**Robbins-Monro conditions**: Ση_k = ∞ (enough total travel to reach w*) and Ση_k² < ∞ (finite total noise).
**Claim** (ours, standard): under section 4 assumptions, with η_k ≤ 1/L and both conditions, e_k → 0. Proof: e_{k+1} ≤ (1 − η_kμ)e_k + Cη_k², C = Lσ²/(2B). Summing, μ Σ η_k e_k ≤ e_0 + C Ση_k² < ∞; since Ση_k = ∞, liminf e_k = 0. Also e_k + C Σ_{j≥k} η_j² is non-increasing and non-negative, so it converges; its tail term tends to zero, so e_k converges, hence to 0. ∎
Note: Murphy eq. 8.61 (p. 295) states different conditions (η_t → 0 and Ση²/Ση → 0). Use Robbins-Monro as above (`bcn18` eq. 4.19, p. 28).

**Theorem (rate O(1/k))**: `bcn18` Theorem 4.7, pp. 28-29; proof in appendix A.

**Why O(1/k) and no better.** For strongly convex f with noisy gradients no method can guarantee better than Ω(1/k) in the worst case (`bcn18` p. 37).

**Exact case** (ours): on the quadratic, η_k = 1/(k+1) makes w_k the running mean of z̄, so e_k = σ²/(2Bk): the sample-mean variance, unimprovable.

**Fragility** (ours, computed, w_0 = 3, η_k = β_s/(1 + k), k from 1; here β_s is the step constant, not momentum): with β_s = 2 the gap at k = 100 is 0.0066 and at k = 10⁵ is 6.7·10⁻⁶. With β_s = 0.2 (< 1/μ) it is 0.82 and 0.052: the rate falls to about k^{−0.4}. `bcn18` p. 29 cites an example (Nemirovski et al.) where overestimating μ leaves the distance above 10⁻² after 10⁹ steps.

### 5.2 Stagewise (step) decay

Halve η when the gap is within twice its floor. Each stage then needs a number of steps proportional to 1/η, so halving η doubles the stage, and the overall rate is O(1/k) (`bcn18` pp. 27-28, Figure 4.1).

**Computed** (ours, quadratic, w_0 = 3): target gap twice the floor of η = 0.01, i.e. 0.00503. Constant η = 0.01: 373 steps. η = 0.1 until the gap is twice its floor (25 steps), then 0.01: 25 + 146 = **171 steps**.

### 5.3 Schedules used in practice

| Name | η_k | Source |
| --- | --- | --- |
| Step | η_0 γ^{(number of milestones passed)} | Murphy p. 295; SGDR p. 4 (÷5 at epochs 60, 120, 160); Goyal p. 6 (÷10 at epochs 30, 60, 80) |
| Exponential | η_0 e^{−λk} | Murphy p. 295; "typically too fast", p. 296 |
| Polynomial | η_0(ak + 1)^{−α} | Murphy p. 296; α = 1/2 common |
| Linear | η_0 − (1 − α)η_0 k/T, then αη_0 | [Shallue et al.](https://arxiv.org/pdf/1811.03600) p. 15 |
| Cosine | η_min + (η_max − η_min)(1 + cos(πk/T))/2 | [Loshchilov and Hutter](https://arxiv.org/pdf/1608.03983) eq. 5, p. 4; with optional warm restarts |

The theory above justifies decay; it does not single out cosine or linear. Those are empirical.

### 5.4 Iterate averaging

Return w̄_K = (1/K)Σ w_k instead of the last iterate. **On a quadratic the noise is removed for any constant step** (ours): summing w_{k+1} = w_k − η(H(w_k − w*) + ξ_k), where ξ_k = g_k − ∇f(w_k), gives

w̄ − w* = −H⁻¹ [ (1/K)Σ ξ_k + (w_{K+1} − w_1)/(ηK) ].

The first term is a sample mean of noise, with variance of order 1/K whatever η is; the second is the forgotten start. On the mean-estimation example e(w̄) ≈ σ²/(2BK). Computed with η = 0.5, w_0 = 0: K = 100 gives 0.0049 (predicted 0.005) while the last iterate stays at 0.167; K = 1000 gives 0.00050.

General case: with steps of order k^{−a}, a ∈ (1/2, 1), the averaged iterate has squared error O(1/k) with, in some cases, the optimal constant, unaffected by conditioning (Polyak-Juditsky, `bcn18` pp. 49-50; hard to achieve in practice).

## 6. Batch size

### 6.1 What the bound says

F = ηLσ²/(2μB) depends on η and B through **η/B**, while the rate 1 − ημ depends on η alone. Keep η/B fixed and multiply both by m: same floor bound, m times fewer steps, and (for small ημ) the same number of examples. This is the **linear scaling rule**. Goyal's argument (p. 3): if ∇ℓ barely changes over m small steps, one step with m-fold batch and m-fold η does the same.

If instead η is held fixed, a larger batch lowers the floor but not the rate: simple SGD with step η/B and mini-batch with η reach the same floor at the same total computation (`bcn18` p. 31).

### 6.2 Where it ends

η ≤ 1/L (or 1/(LM_G)) does not grow with B, so one cannot keep multiplying (`bcn18` p. 31). Exact quadratic (ours, η = 0.1m, B = m, σ² = 1):

| m | η | exact floor | bound |
| --- | --- | --- | --- |
| 1 | 0.1 | 0.0263 | 0.05 |
| 2 | 0.2 | 0.0278 | 0.05 |
| 4 | 0.4 | 0.0313 | 0.05 |
| 8 | 0.8 | 0.0417 | 0.05 |
| 10 | 1.0 | 0.05 | 0.05 |
| 16 | 1.6 | 0.125 | (bound no longer applies) |
| 19 | 1.9 | 0.5 | (no bound) |
| 20 | 2.0 | none: oscillates and grows | |

Steps to reach gap 0.0526 from w_0 = 3: B = 1: 25 steps (25 examples); B = 2: 12 (24); B = 4: 6 (24).

### 6.3 The noise scale

[McCandlish et al.](https://arxiv.org/pdf/1812.06162), section 2.2, pp. 5-6. With gradient G, Hessian H, per-example covariance Σ, expand to second order:
E L(θ − εĝ) = L(θ) − ε‖G‖² + (ε²/2)(GᵀHG + tr(HΣ)/B).
Minimising over the step ε: ε_opt = ε_max/(1 + B_noise/B), B_noise = tr(HΣ)/(GᵀHG), ε_max = ‖G‖²/(GᵀHG). Their ε is our η. So the best step grows linearly while B ≪ B_noise and saturates when B ≫ B_noise: linear scaling is the small-batch regime. Compute efficiency is half at B = B_noise. Caveats they list (p. 8): local, greedy, quadratic, silent on generalisation. Measured critical batch sizes range from about 20 (an SVHN autoencoder) to over 10 million (Dota), and grow by an order of magnitude or more during training (pp. 9, 11).

### 6.4 Increasing the batch instead

`bcn18` Theorem 5.1 and Corollary 5.2 (pp. 41-43): grow the batch geometrically, B_k = ⌈τ^{k−1}⌉ with τ > 1, keep η constant, and convergence is linear, with total gradient evaluations O(1/ε) when τ ≤ (1 − ημ/2)^{−1}. [Smith et al.](https://arxiv.org/pdf/1711.00489) (pp. 1-5): on CIFAR-10 and ImageNet, multiplying B at the points where the schedule would divide η gives nearly the same curves in epochs with fewer updates; they stop growing B around n/10 and then decay η (p. 2).

## 7. Total cost against full gradient descent

Take training error of a finite sum, strongly convex case, ignore constants.

- Full gradient: O(κ log(1/ε)) steps (Bottou-Bousquet p. 7), each n gradients: **nκ log(1/ε)**.
- SGD: the floor must be ≤ ε, so η ∼ ε μB/(Lσ²), and reaching it takes (1/(ημ)) log steps: total examples about **(Lσ²/(μ²ε)) log(1/ε)** with constant η, and Lσ²/(μ²ε) with decaying steps. **No n** (`bcn18` p. 19; eq. 4.24, p. 30).

So SGD wins when n is large and ε moderate; full gradient wins for high accuracy on a small set (`bcn18` p. 19: with more epochs the batch method eventually reaches lower training error, Figure 1 below). The familiar form "n log(1/ε) against 1/ε" hides κ and σ².

**For test error** (`bcn18` section 4.4, pp. 35-37): with a time budget T_max and the favourable statistical rate E ∼ 1/n + ε, SGD reaches excess error ∼ 1/T_max and batch gradient ∼ log T_max / T_max. Table 4.1. It is an asymptotic upper-bound argument, and the same authors say it would be premature to conclude that SG is a perfect solution (section 4.5, p. 37).

Cost per step: gradient of one example O(d) for a linear model (Bottou-Bousquet p. 7).

## 8. Momentum

With noise handled by the step size, a second cost remains that noise does not explain: on an ill-conditioned f one step size cannot suit all directions (<Link id="curvature" />). Momentum attacks that cost. **It does not attack the noise.**

### 8.1 Forms

- Polyak heavy ball: w_{k+1} = w_k − η∇f(w_k) + β(w_k − w_{k−1}) (`bcn18` eq. 7.1, p. 68).
- Buffer: m_{k+1} = β m_k + g_k, w_{k+1} = w_k − η m_{k+1}. Same as above for constant η (Goyal p. 4; if the buffer stores ηg instead, a change of η needs "momentum correction").
- As a sum: w_{k+1} − w_k = −η Σ_{j≤k} β^{k−j} g_j (`bcn18` p. 69). A constant gradient is amplified by 1/(1 − β), ten times at β = 0.9 (Murphy pp. 287-288); alternating gradients cancel.
- Exponential average form m ← βm + (1 − β)g is the same with η replaced by η(1 − β) (ours). The graph gist uses "exponential average": say which form.
- **Nesterov**: evaluate the gradient at the look-ahead point w_k + β(w_k − w_{k−1}) (`bcn18` eq. 7.4-7.5, p. 70; Sutskever eq. 3-4). O(1/k²) against O(1/k) for gradient descent on convex smooth f **with exact gradients** and suitable β_k → 1 (`bcn18` p. 70). On a quadratic, along an eigendirection with eigenvalue λ, Nesterov acts like heavy ball with momentum β(1 − ηλ) (Sutskever Theorem 2.1, p. 4).

### 8.2 Quadratics: κ becomes √κ

f(w) = ½(w − w*)ᵀH(w − w*), eigenvalues in [μ, L].
- Gradient descent, best constant step 2/(L + μ): error factor (κ − 1)/(κ + 1) per step.
- Heavy ball, η = 4/(√L + √μ)², β = ((√κ − 1)/(√κ + 1))²: asymptotic factor **(√κ − 1)/(√κ + 1)** (`bcn18` eq. 7.2, p. 69). Proof in appendix C.

**Computed** (ours): H = diag(1, 100), start (1, 1), reduce the norm by 10⁶. Gradient descent (factor 0.980): **691** steps. Heavy ball (η = 4/121, β = 0.669, factor 0.818): **93** steps.

### 8.3 Not all strongly convex functions

[Lessard, Recht, Packard](https://arxiv.org/pdf/1408.3595) section 4.6, pp. 23-24: the one-dimensional f with f'(x) = 25x for x < 1, x + 24 for 1 ≤ x < 2, 25x − 24 for x ≥ 2 has μ = 1, L = 25. Heavy ball with the quadratic-optimal η = 1/9, β = 4/9 started at x_0 = x_{−1} = 3.3 falls into a 3-cycle and never converges. Reproduced (ours): the cycle is −1.802, 2.116, 0.647. Gradient descent converges on this function. So do not write "momentum gives √κ for strongly convex functions". Nesterov's method does have a global accelerated rate there (their pp. 21-22).

### 8.4 Under noise

On the quadratic direction with curvature h and gradient noise variance σ²/B, heavy ball is an AR(2) recursion w_{k+1} = (1 + β − ηh)w_k − βw_{k−1} − ηξ_k. Its stationary loss (ours; verified by simulation at (η, β) = (0.1, 0.9): 0.2556 against 0.2568 predicted) is

**floor = ησ²(1 + β) / (2B(1 − β)(2(1 + β) − ηh))**, stable for 0 < ηh < 2(1 + β).

β = 0 gives section 4.3. For small ηh it is ησ²/(4B(1 − β)): **the floor of SGD with step η/(1 − β)**. Check: η = 0.01, β = 0.9 gives 0.02507; plain SGD with η = 0.1 gives 0.02632. With the optimal quadratic tuning above (σ² = 1), the floors in the directions h = 1 and h = 100 are 0.0253 and 2.52, against 0.005 and 0.50 for gradient descent at 2/101: five times higher.

Evidence that momentum does not beat noise:
- Sutskever pp. 2-3: the gain is in the early "transient phase"; theory predicts it is lost in the final, noise-dominated phase.
- [Kidambi et al.](https://arxiv.org/pdf/1803.05591) (pp. 1-3): there are linear regression problems where stochastic heavy ball with any step and momentum does no better than SGD, although a different accelerated method does. They attribute momentum's practical gains to mini-batching.
- `bcn18` p. 69 (2018): guarantees for momentum with stochastic gradients are "elusive"; p. 70: acceleration can only improve constants, not the O(1/k) rate.

An interactive account of the quadratic analysis, including the noisy case: [Goh, Why momentum really works](https://distill.pub/2017/momentum/) (Distill 2017, CC-BY).

## 9. Nonconvex objectives

Drop strong convexity; keep (a), (c), (d), and f ≥ f_inf. Nothing is promised about the minimum, only that gradients are small on average.

**Theorem** (`bcn18` Theorem 4.8, p. 32, with our constants). For η ≤ 1/L,
(1/K) Σ_{k<K} E‖∇f(w_k)‖² ≤ ηLσ²/B + 2(f(w_0) − f_inf)/(ηK).
Proof in appendix E. Again a floor proportional to η/B plus a term that decays.
**Choosing η for a known horizon** (ours, standard): with Δ = f(w_0) − f_inf, η = min(1/L, √(2ΔB/(Lσ²K))) gives at most 2√(2ΔLσ²/(BK)) + 2ΔL/K: rate O(1/√K) in squared gradient norm, O(1/K) if σ = 0.
**Diminishing steps** (Theorems 4.9-4.10, p. 33): under Robbins-Monro conditions, liminf E‖∇f‖² = 0, and the η_k-weighted average tends to 0. Under extra smoothness (Corollary 4.12, p. 34), E‖∇f(w_k)‖² → 0.
Small gradient does not mean minimum: saddle points qualify.

## 10. Evidence

### 10.1 SGD against batch methods
RCV1 logistic regression (`bcn18` Figure 3.1, p. 18): SGD with α = 4 is far ahead of L-BFGS in the first epochs; L-BFGS catches up after several (figure 1).

### 10.2 Large batches: Goyal et al.
ResNet-50, ImageNet, 90 epochs, Nesterov momentum 0.9, η = 0.1·B/256, per-GPU batch 32, 5 runs each (pp. 6-9).

| B | η | top-1 validation error |
| --- | --- | --- |
| 256 | 0.1 | 23.60 ± 0.12 |
| 8k, no warmup | 3.2 | 24.84 ± 0.37 |
| 8k, constant warmup | 3.2 | 25.88 ± 0.56 |
| 8k, gradual warmup | 3.2 | 23.74 ± 0.09 |
| 16k | 6.4 | 24.79 ± 0.27 |
| 32k | 12.8 | 27.55 ± 0.28 |
| 64k | 25.6 | 33.96 ± 0.80 |

Flat from 64 to 8k, then rising; beyond 64k training diverges. Keeping η = 0.1 or scaling by √m at 8k "work poorly" (p. 9). The degradation shows in training error too, so it is an optimisation problem, not only generalisation (p. 9). Warmup belongs to `adam`.

### 10.3 Shallue et al. (2019)
35 workloads, 168,160 trained models, metaparameters retuned at **every** batch size; measure steps to a target validation error.
- Three regimes (p. 15): perfect scaling (steps halve when B doubles), diminishing returns, no benefit. Perfect scaling ends between B = 2⁴ and 2¹³; the largest useful batch is between about 2⁹ and 2¹⁶ (p. 28).
- Linear decay did at least as well as other schedules on ResNet-50 (p. 15).
- **Momentum** extends perfect scaling to larger batches but performs identically to SGD at small batches (section 4.4, p. 19); on ResNet-8 the limit moves from 16 to 256 (p. 30).
- Out-of-sample error: **no evidence that larger batches hurt** (p. 1). Under a fixed step budget large batches look better, under a fixed epoch budget small ones do (pp. 26-29).
- They found no reliable support for any proposed learning-rate heuristic and recommend retuning (p. 28).
- Limitation they state: results use the best trial found, with hand-chosen search spaces (pp. 30-31).

### 10.4 The generalisation dispute
- **For a gap:** [Keskar et al.](https://arxiv.org/pdf/1609.04836) (2017): six networks, large batch = 10% of data against 256, Adam. Test accuracy e.g. 80.04 → 77.26 (C1), 63.08 → 57.81 (C4) with similar training accuracy (Table 2, p. 4). They blame sharp minima (p. 3).
- **Against the explanation:** [Dinh et al.](https://arxiv.org/pdf/1703.04933) (2017): in ReLU networks, reparametrising can make a minimum arbitrarily sharp without changing the function (pp. 1-2), so sharpness as defined cannot by itself explain generalisation.
- **Against the gap:** Goyal (training error, warmup) and Shallue (tuning and budget).
Write: disputed; a gap observed at fixed tuning largely closes when tuning and budget are matched in the studied workloads. Do not write that small batches generalise better, or that they never do.

### 10.5 Decay and momentum
- [SGDR](https://arxiv.org/pdf/1608.03983) Table 1, p. 6, WRN-28-10, median test error %: step schedule 4.24 (η_0 = 0.1) and 4.13 (η_0 = 0.05) on CIFAR-10; cosine over 200 epochs without restart 3.86 (the table's T_0 = 200 row). CIFAR-100: 20.33 and 20.21 against 19.98. Small differences, few runs; the authors say so.
- Sutskever: tuned momentum and initialisation closed most of the gap to Hessian-free optimisation on deep autoencoders.
- Heavy tails: [Zhang et al.](https://arxiv.org/pdf/1912.03194) (pp. 1-3) report gradient noise that looks well concentrated for ResNet on ImageNet and heavy-tailed for BERT pretraining, where the variance estimate does not settle. Then assumption (d) fails and clipping helps.

## 11. Variants and when each is right

Give this as a table in the chapter, with the thresholds.

| Variant | Right choice when | Cost or risk | Threshold and source |
| --- | --- | --- | --- |
| Full gradient descent | n small, high accuracy wanted, or many cheap passes available | n gradients per step | Cost nκ log(1/ε) against about Lσ²/(μ²ε): choose full only if the first is smaller (section 7; `bcn18` pp. 19, 36; constants ignored) |
| SGD, B = 1 | streaming data, very large n, hardware gives no parallel speed-up | noisiest; poor hardware use | per example it matches mini-batch in theory when step is scaled (`bcn18` p. 31) |
| Mini-batch | parallel hardware | wasted work if too large | useful up to about B_noise; half efficiency at B = B_noise (McCandlish pp. 6-7, 10). Measured limits 2⁴-2¹³ for perfect scaling (Shallue p. 28) |
| Sampling with replacement | analysis | some examples skipped | theorem of section 4 applies |
| Reshuffling per epoch | the default in practice | gradients biased within an epoch | own theory, step ≤ 1/L for strongly convex components (Mishchenko p. 6) |
| Constant step | early training; interpolation (σ² ≈ 0); tracking | stops at floor ∝ η/B | η ≤ 1/L or 1/(LM_G) (`bcn18` pp. 24, 26) |
| 1/k steps | strongly convex with a known lower bound on μ (e.g. from a ridge term) | very slow if μ overestimated | constant > 1/μ (`bcn18` pp. 28-29, 37) |
| Stagewise decay | progress visibly stalls | needs a stall rule | halve when gap ≤ twice the floor; stage length ∝ 1/η (`bcn18` p. 27) |
| Cosine or linear decay | fixed training budget known in advance | must pick T | no theoretical threshold; empirical (SGDR p. 6; Shallue p. 15) |
| Iterate averaging | convex or nearly quadratic, noise-dominated end | extra copy of w; hard to tune in theory's form | steps k^{−a}, a ∈ (1/2, 1) (`bcn18` p. 49). Nonsmooth strongly convex: average only the last fraction of iterates, since the full average can be Ω(log T/T); smooth: last iterate with 1/t steps is already O(1/T) ([Rakhlin, Shamir, Sridharan](https://arxiv.org/pdf/1109.5647) pp. 1-2) |
| Heavy ball | ill-conditioned, low noise: large batches, early phase | raises floor at small step; may cycle beyond quadratics | gain over SGD appears beyond SGD's perfect-scaling batch size (Shallue p. 19); tuning needs μ, L (`bcn18` p. 69) |
| Nesterov | convex smooth with exact gradients; large β unstable for heavy ball | same noise problem | O(1/k²) against O(1/k) (`bcn18` p. 70); tolerates larger β (Sutskever p. 3) |
| Linear scaling of η with B | B below the noise scale, as a starting guess | diverges or degrades when large | held to 8k for ResNet-50/ImageNet with warmup (Goyal p. 1); no universal limit (Shallue p. 28): retune |
| Growing the batch | the hardware can take larger batches late in training | memory | τ ≤ (1 − ημ/2)^{−1} (`bcn18` p. 43); B up to about n/10 (Smith p. 2) |
| Variance reduction (SVRG, SAGA, SAG) | fixed finite training set, strongly convex, high accuracy, moderate n | full passes or n stored gradients | cost (n + κ) log(1/ε); may beat SG when κ ≫ n, not for very large n (`bcn18` p. 49) |

## 12. Limits and open questions

- The bound is about training or expected **objective** value under strong convexity; neural networks are not strongly convex.
- It is silent on which minimiser is found and on test error (<Link id="generalisation" />; `linear` for least squares).
- σ² uniform in w is false on least squares (section 4.2); heavy tails break a finite σ² altogether.
- L and μ are unknown in practice, so η is tuned, and the best schedule is found by search.
- Reshuffling, not sampling, is what code does.
- One η serves every coordinate. When gradient scales differ across coordinates this wastes steps, and `bcn18` p. 37 notes the constants grow with L/μ and σ²/μ. → <Link id="adam" />.

## 13. Appendices for the chapter

### A. O(1/k) rate (`bcn18` Theorem 4.7, pp. 28-29, in our symbols)
η_k = a/(γ + k), k ≥ 1, with a > 1/μ, γ > 0, η_1 ≤ 1/L. Then e_k ≤ ν/(γ + k), ν = max{a²Lσ²/(2B(aμ − 1)), (γ + 1)e_1}.
Proof. As in section 4, e_{k+1} ≤ (1 − η_kμ)e_k + Lη_k²σ²/(2B). Induction; k = 1 holds by the second entry of ν. Write K = γ + k and C = Lσ²/(2B). Then
e_{k+1} ≤ (1 − aμ/K)ν/K + a²C/K² = (K − 1)ν/K² − [(aμ − 1)ν − a²C]/K².
The bracket is ≥ 0 by the first entry of ν. And (K − 1)/K² ≤ 1/(K + 1) since K² ≥ (K + 1)(K − 1). ∎

### B. Averaging
Section 5.4, plus Polyak-Juditsky statement.

### C. Heavy-ball spectral proof (ours, standard)
Along an eigenvector with eigenvalue λ, e_{k+1} = (1 + β − ηλ)e_k − βe_{k−1}. Roots of r² − (1 + β − ηλ)r + β = 0 have product β. They are complex or equal when (1 + β − ηλ)² ≤ 4β, i.e. (1 − √β)² ≤ ηλ ≤ (1 + √β)², and then |r| = √β. To cover [μ, L], set ημ = (1 − √β)², ηL = (1 + √β)²: η = 4/(√L + √μ)², √β = (√κ − 1)/(√κ + 1). The error is then O(k β^{k/2}) (the factor k from the double roots at the endpoints). ∎ Quadratics only.

### D. Variance reduction (`bcn18` section 5.3, pp. 46-49; Murphy pp. 297-298)
SVRG: at a snapshot w̃ compute ∇f(w̃); then step with g = ∇ℓ_i(w) − ∇ℓ_i(w̃) + ∇f(w̃). Unbiased, and its variance vanishes as w, w̃ → w*. With f strongly convex (constant μ), L-smooth components, m inner steps and ρ = (1/(1 − 2ηL))(1/(mμη) + 2Lη) < 1, each outer loop multiplies E[f − f*] by ρ; it costs 2m + n component gradients. SAGA keeps the last gradient of each example. In deep networks augmentation, dropout and batch normalisation break the assumptions (Murphy p. 298).

### E. Nonconvex proof
(A) with η ≤ 1/L: E f(w_{k+1}) ≤ E f(w_k) − (η/2)E‖∇f(w_k)‖² + Lη²σ²/(2B). Sum k = 0..K−1, use E f(w_K) ≥ f_inf, divide by ηK/2. ∎

## 14. Check-yourself ideas (with answers)

1. Quadratic, η = 0.1, B = 1, σ² = 1: what gap does SGD stall at, and what is the bound? (0.0263; 0.05.)
2. You quadruple B and η together from (0.1, 1). New exact floor? (η = 0.4, B = 4: 0.4/(8·1.6) = 0.0313, not 0.0263.) And at m = 20? (η = 2: no floor.)
3. New setting: estimating a mean online with η_k = 1/k. Show w_k is the sample mean and give the error. (σ²/(2Bk).)
4. A colleague sees training loss plateau and adds β = 0.9 keeping η. What happens to the plateau? (Rises, about tenfold at small η.)
5. Target gap ε on a problem with σ² doubled: what happens to the examples needed? (Doubles; n does not enter.)
6. Why can Theorem 4 not be applied to least squares over all of R^d, and what replaces the step condition? (Variance grows with distance; η ≤ 1/(LM_G).)

## 15. Figures (`public/figures/sgd/`)

Cropped from source PDFs; all legible at 390 px. Use in this order.

1. `sg-vs-lbfgs.webp` (914×743). Caption: "Training loss against examples read, logistic regression on RCV1: SGD (red) is far ahead for the first passes, and the batch method L-BFGS (blue) catches up later. Bottou, Curtis and Nocedal (2018), Figure 3.1." Their R_n is our f.
2. `halving-steps.webp` (1400×728). "Halving the step each time the gap nears its floor lowers the floor at the price of twice as many steps. Bottou et al., Figure 4.1." Their α is our η, F is f, F_α the floor. Fine print is small at 390 px but the curves and labels read.
3. `error-vs-batch.webp` (1000×544). "ImageNet top-1 error against batch size with linear scaling and warmup: flat to 8k, then rising. Goyal et al. (2017), Figure 1." Band is ± two standard deviations.
4. `optimal-rate-vs-batch.webp` (775×453). "Best constant learning rate against batch size for an SVHN classifier: linear at first, then level. McCandlish et al. (2018), Figure 5, left."
5. `steps-vs-batch.webp` (1098×1098). "Steps to a target error against batch size; the dashed line is perfect scaling. Four of nine panels of Shallue et al. (2019), Figure 1 (CC BY 4.0), rearranged." Small tick labels at 390 px; consider full width.
6. `heavy-ball-cycle.webp` (1307×434). "Heavy ball with quadratic-optimal parameters cycling forever on a strongly convex function. Lessard, Recht and Packard (2016), Figure 7."

No interactive figure exists. Worth building (not required): the 1-D quadratic with sliders for η, B, β showing exact and simulated gap.

## 16. Source folders, and what is not verified

Folders under `library/papers/`: bcn18, robbins-monro, goyal17, shallue19, sutskever13, lessard16, kidambi18, sgdr, smith18, keskar17, mccandlish18, bottou-bousquet08, rakhlin12, zhang-heavytail, rr20, dinh17, goh-momentum (HTML). Books added to `tools/sources.py`: understanding-machine-learning-theory-algorithms, pml-book.

Computation: every number marked "ours, computed" or "simulated" came from a numpy script (seed 0; 400,000 runs for section 4.3). It asserted: simulation within 2% of the exact gap at η = 0.1, 0.5, 1, k = 80; exact ≤ bound for k < 200 at η = 0.01, 0.1, 0.7, 1; all passed. The script was kept in `/tmp/sgdcheck/sgd.py`; the finisher should write `checks/sgd.py` from the formulas of sections 4.3, 5, 8 and 8.4.

Not opened or not verified: Rosenblatt, Widrow-Hoff, Novikoff, Kiefer-Wolfowitz, Polyak 1964, Nesterov 1983, Ruppert, Polyak-Juditsky originals; momentum in Rumelhart, Hinton and Williams 1986 (a text search found nothing: do not claim it without opening the paper); Hoffer et al. 2017; SVRG, SAGA and SAG originals (from `bcn18` and Murphy); Goh's article was skimmed, not used for any number.

## Textbook pages from the old plan

PDF pages, as printed by `tools/sources.py page`.

- Murphy, section 8.2.4, p. 317, and section 8.4, pp. 322-328: standard account.
