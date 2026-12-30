# Source pack: `adam` (Adam, with `adamw` and `warmup`)

"Ours" marks a derivation, example or computation made for this pack. All are elementary: present them as standard unless a line says otherwise. Every "ours" number is checked by `book/packs/adam-check.py`. Page numbers are printed pages unless marked "PDF p.". PDFs are under `library/papers/<folder>/paper.pdf` (section 16).

## 0. Assignment

- Anchor chapter. `src/graph.ts`: `adam` ("How can step sizes adapt to each parameter's recent gradients?", needs `momentum`, `variance`). It covers `adamw` (needs `adam`) and `warmup` (needs `sgd`; `decay` needs `warmup`). Keep those ids reachable.
- `sgd` ends: one step size serves all coordinates. Start there.

### The entry, corrected

**Essence (corrected).** Adam divides an average of recent gradients by their recent root mean square, coordinate by coordinate. The gradient's units cancel, so the learning rate sets the scale of every move, and how steady the gradient is (its recent mean against its root mean square) sets the fraction used. That fraction is near 1 for a steady gradient and small for noise, **but it can exceed 1**, up to 7.27 at the defaults.

**Question.** The student can choose one step size for all weights, but cannot handle gradient scales that differ by orders of magnitude, or say what normalising them loses.

**Main result** (section 4). eps = 0, beta1² < beta2 < 1, v_k > 0. (a) Multiplying one coordinate's whole gradient sequence by c > 0 leaves its updates unchanged. (b) At **every** step, not only large k, |update| ≤ η (1 − β1)/√((1 − β2)(1 − β1²/β2)) = 7.27 η at the defaults, and no smaller constant works. (c) A constant gradient gives exactly η. (d) Independent zero-mean noise gives about 0.23 η in root mean square once about 20 steps have passed, and η at the first step.

Where the sources or the computation disagree with `book/chapter-plans/adam.md`:

1. **The paper's step bound: the contradiction is real.** Exact wording, p. 2: "The effective stepsize has two upper bounds: |Δt| ≤ α · (1 − β1)/√(1 − β2) in the case (1 − β1) > √(1 − β2), and |Δt| ≤ α otherwise." These are stated as upper bounds, with ≤. Page 3 adds that the first case happens when a gradient "has been zero at all timesteps except at the current timestep", and then that steps are "approximately bounded" by α, |Δt| ≲ α. At the defaults the first bound is 3.16 α. **Two equal gradients after a long run of zeros give 4.25 α**, twelve give 6.57 α (ours). So the stated inequality is false as written; the single-spike value and the "approximately" remark about typical gradients are not affected. The entry need not use geometric growth: a short burst is enough.
2. The "otherwise" case is false too: at β2 = 0.99 (1 − β1 = √(1 − β2), where p. 3 says |m̂/√v̂| < 1) a burst reaches 2.13 (ours).
3. **"The consistency of the gradient's sign"** is inexact: the ratio depends on magnitudes too, and exceeds 1. See the corrected essence.
4. **"For large t each update is at most ..."**: it holds at every step (one-line proof, section 4.3).
5. **AdamW and PyTorch.** The paper does not multiply the decay by α. **PyTorch does**: `param.mul_(1 - lr * weight_decay)`. So PyTorch's λ equals the paper's λ divided by α.
6. **"At t = 1 every coordinate moves by alpha on one sample"**: on one *batch*, and only where |g| is much larger than eps.
7. The entry's Murphy pages are PDF pages. Printed: warmup p. 296, adaptive methods pp. 299-301.
8. **"Noise steps do not vanish, so decay is still needed"** is right, and the resulting spread on a quadratic is √(ησ/(2h)), so it shrinks like √η (section 11).

### Order of ideas

1. History. 2. One step size fails on unequal scales; divide by a per-coordinate scale. AdaGrad. 3. Forget old gradients; correct the start-up bias. → Core statement. 4. Scale invariance and the step bound. 5. Signal, noise, curvature. 6. Failure of convergence. 7. Decoupled decay. 8. Warmup. 9. Evidence. 10. Variants. 11. Limits.

> **Core statement (suggested).** **The normalised step.** Adam moves each weight by the learning rate times the ratio of the recent mean of its gradient to its recent root mean square, so rescaling the gradient changes nothing and the learning rate is a distance in weight space.

### Neighbours own these: give the result needed, then link

| Chapter | Owns |
| --- | --- |
| `gradients` | steepest descent under a norm, including sign descent |
| `sgd` | the noise floor, momentum, schedules, linear scaling |
| `curvature` | Hessian, conditioning, Newton |
| `mle` | Fisher information |
| `batchnorm` | weight decay on scale-invariant weights |
| `block` | pre-norm and post-norm |
| `ridge` | weight decay as a penalty (its text already sends the reader to `adamw`) |

### What must survive from old chapters

No `adam.mdx`, `adamw.mdx` or `warmup.mdx` exists, and `book/exercises/adam.yaml` has no match. Links to honour:

- `book/chapters/ridge.mdx` line 88: "With Adam they differ, because Adam rescales the gradient of each weight and would rescale the penalty along with it. `<Link id="adamw" />` applies the shrinking separately."
- `book/chapters/experiment.mdx` line 19: Adam's two moments make, with weights and gradients, four FP32 arrays, 16 bytes per trainable scalar; "Decoupled weight decay multiplies weights in place and adds no array." The chapter should confirm both facts.
- `src/graph.ts`: `ridge` → `adamw` ("Both shrink the weights by a fixed factor in every step."). Gists: `adam` "divides a bias-corrected first-moment estimate by the square root of a bias-corrected second-moment estimate"; `warmup` "raises the rate over early steps while optimizer statistics and activations settle".

### Notation

As in the `sgd` pack: w ∈ R^d the weights, f the objective, g_k the stochastic gradient, η step size, B batch size, k step index, β momentum coefficient, σ² gradient noise variance, H Hessian. Add:

- At step k = 1, 2, ..., g_k is the batch gradient at w_{k−1}. All vector operations are by coordinate. j indexes coordinates, i past steps.
- β1, β2 ∈ [0, 1) decay rates, ε ≥ 0 the denominator constant, m_k and v_k the averages, m̂_k and v̂_k their corrected forms.
- Δ_k = m̂_k/(√v̂_k + ε), so w_k = w_{k−1} − ηΔ_k. Call Δ the **normalised step**.
- K(β1, β2) = (1 − β1)/√((1 − β2)(1 − β1²/β2)) the step constant. ρ = β1²/β2.
- λ weight decay rate. Papers write η as α, w as θ or x, k as t.

## 1. History and credit

- **Before 2010.** Per-parameter step sizes are old: Jacobs 1988 (delta-bar-delta) and Riedmiller and Braun 1993 (Rprop, sign of the gradient with one step size per weight). Neither was opened; Rprop is described on Hinton's slides (below).
- **2010-2011, AdaGrad.** [Duchi, Hazan and Singer](https://jmlr.org/papers/volume12/duchi11a/duchi11a.pdf) (JMLR 12:2121-2159; preliminary version COLT 2010). Motivation: rare features are informative, so frequent features should get low rates and rare ones high rates (pp. 2121-2122). [McMahan and Streeter](https://arxiv.org/pdf/1002.4908) (COLT 2010) studied the same adaptation **concurrently and independently** (Duchi p. 2125). Credit both.
- **2012, RMSProp.** Never published as a paper. Lecture 6e of Hinton's Coursera course, [slides](https://www.cs.toronto.edu/~tijmen/csc321/slides/lecture_slides_lec6.pdf) by Hinton with Srivastava and Swersky (PDF pp. 26-29). It starts from Rprop: with mini-batches, dividing each gradient by its own size does not average (a weight with gradient +0.1 nine times and −0.9 once should stay put, but sign steps move it far, p. 28). So divide by a slowly moving root mean square: MeanSquare_k = 0.9 MeanSquare_{k−1} + 0.1 g_k². The slide credits the observation that this works much better to "Tijmen Tieleman, unpublished" (p. 29). Cite as Tieleman and Hinton 2012.
- **2014/2015, Adam.** [Kingma and Ba](https://arxiv.org/pdf/1412.6980), ICLR 2015. "Adaptive moment estimation" (p. 1); they thank Tom Schaul for coining the name (p. 10). Stated design: combine AdaGrad's handling of sparse gradients with RMSProp's handling of non-stationary objectives (pp. 1, 10). What is new against RMSProp with momentum: momentum is taken on the gradient before the division, not on the rescaled gradient, and both averages are bias-corrected (p. 5).
- **2017, AdamW.** [Loshchilov and Hutter](https://arxiv.org/pdf/1711.05101), ICLR 2019. The decay rule itself is from Hanson and Pratt 1988 (their p. 2; original not opened).
- **2018, the convergence dispute.** [Reddi, Kale and Kumar](https://arxiv.org/pdf/1904.09237), ICLR 2018: the proof in the Adam paper is wrong and there are convex problems where Adam fails. **2022**, [Zhang, Chen, Shi, Sun and Luo](https://arxiv.org/pdf/2208.09632), NeurIPS: with the problem fixed first and β2 large, unmodified Adam converges.
- **2018, factored and matrix preconditioners.** [Shazeer and Stern](https://arxiv.org/pdf/1804.04235) (Adafactor); [Gupta, Koren and Singer](https://arxiv.org/pdf/1802.09568) (Shampoo).
- **2019-2020, warmup.** [Liu et al.](https://arxiv.org/pdf/1908.03265) (RAdam, ICLR 2020); [Xiong et al.](https://arxiv.org/pdf/2002.04745) (ICML 2020).
- **2024, why Adam on language.** [Kunstner et al.](https://arxiv.org/pdf/2402.19449).

Do not claim that Adam is proven to converge in the original paper, or that RMSProp is Hinton's alone.

## 2. Diagonal preconditioning

### 2.1 The failure

Take f(w) = (100 w_1² + w_2²)/2. Gradient descent is stable only for η < 2/100, and with η = 0.01 it solves w_1 in one step while w_2 shrinks by 0.99 per step: **653 steps** from (1, 1) to reduce ‖w‖ by 1000 (ours). The cause is units: g_j has units of loss per unit of w_j, so ηg_j is not a quantity of the same kind as w_j unless η carries a unit that differs by coordinate.

**Preconditioning.** w_k = w_{k−1} − η P^{−1} g_k with P positive definite. A **diagonal** P gives each coordinate its own step size and costs d numbers. By `gradients`, this is steepest descent in a different norm. Newton takes P = H (`curvature`), which needs d² numbers.

### 2.2 AdaGrad

G_k = Σ_{i≤k} g_i² (by coordinate), w_k = w_{k−1} − η g_k/(√G_k + ε). ([Duchi](https://jmlr.org/papers/volume12/duchi11a/duchi11a.pdf) p. 2123, their eq. 1 and 5.) The first step moves every coordinate with nonzero gradient by η.

- On the quadratic above, the curvature 100 cancels: g_1 = 100 w_1 and √G_1 = 100 |w_1| scale together. With η = 0.5: **13 steps** (ours).
- Guarantee (convex, bounded domain, Corollary 1, p. 2125): regret at most 2 D∞ Σ_j ‖g_{1:T,j}‖_2, within √2 of the best fixed diagonal metric in hindsight. **Regret** R_T = Σ_{k≤T} [f_k(w_{k−1}) − f_k(w*)] for a sequence of convex losses, against the best fixed w*.
- Sparse features (pp. 2125): if feature j appears with probability min{1, c j^{−α}}, AdaGrad's regret is O(max{log d, d^{1−α/2}} √T), against O(√(dT)) for online gradient descent.

**What fails next.** G_k never decreases. A coordinate with gradients of constant size |g| takes steps η/√k (ours, immediate), even if the loss surface has changed. This is right for convex problems and often too fast a decay for networks ([Reddi](https://arxiv.org/pdf/1904.09237) pp. 1, 3).

## 3. Moment estimates and bias correction

**RMSProp's repair.** Replace the sum by an exponential average, v_k = β2 v_{k−1} + (1 − β2) g_k². **Adam** adds the same average of the gradient:

m_k = β1 m_{k−1} + (1 − β1) g_k,  v_k = β2 v_{k−1} + (1 − β2) g_k²,  m_0 = v_0 = 0,
m̂_k = m_k/(1 − β1^k),  v̂_k = v_k/(1 − β2^k),
w_k = w_{k−1} − η m̂_k/(√v̂_k + ε).

Defaults ([Adam](https://arxiv.org/pdf/1412.6980) p. 2): η = 0.001, β1 = 0.9, β2 = 0.999, ε = 10⁻⁸. The averages look back about 1/(1 − β) steps: 10 and 1000.

**Why the correction** (p. 3). Unrolling, v_k = (1 − β2) Σ_{i≤k} β2^{k−i} g_i². If E g_i² is the same for all i, E v_k = E g² · (1 − β2^k). The factor is the sum of the weights: dividing by it turns v_k into a weighted mean of the squares seen so far. If the second moment drifts there is an error term, which the paper says can be kept small.

**Without it** (ours). Constant gradient, defaults: Δ_1 = 0.1 g/√(0.001 g²) = 3.16, and Δ_k = (1 − β1^k)/√(1 − β2^k) rises to **6.57 at k = 12** before it falls toward 1. With it, Δ_k = 1 at every step. The paper's VAE experiment (section 6.4, p. 8, Figure 4) found instability without correction for β2 near 1.

**The correction works once, at global step 1.** A coordinate that is silent for thousands of steps and then becomes active (a rare token's embedding) has a counter k that is large, so both factors are 1, and it goes through exactly the uncorrected trajectory above (ours). This is the cleanest way into section 4.

**ε** has two jobs: it prevents 0/0, and it caps the amplification of tiny gradients. With a constant g = ε the step is η/2 (ours).

**AdaGrad as a limit** (p. 5): β1 = 0, β2 → 1 and η replaced by η k^{−1/2} give v̂_k → G_k/k and hence the AdaGrad step. Without bias correction the limit does not exist.

## 4. Scale invariance and the step bound

Fix one coordinate, ε = 0, and suppose v_k > 0.

### 4.1 Theorem

For β1² < β2 < 1:
1. **Invariance.** For c > 0, the sequence (c g_1, c g_2, ...) gives the same Δ_k as (g_1, g_2, ...). For c < 0 it gives −Δ_k.
2. **Bound.** For every k and every real sequence, |Δ_k| ≤ K = (1 − β1)/√((1 − β2)(1 − β1²/β2)).
3. **Sharpness.** No smaller constant holds for all sequences.
4. **Constant gradient.** g_i = g ≠ 0 gives Δ_k = sign(g) for every k.

### 4.2 Proof of 1 and 4

m_k is linear in the sequence and v_k is a quadratic form in it: m_k(cg) = c m_k(g), v_k(cg) = c² v_k(g). The correction factors depend only on k. So Δ_k(cg) = (c/|c|) Δ_k(g). For 4, m_k = (1 − β1^k) g and v_k = (1 − β2^k) g². ∎

### 4.3 Proof of 2 and 3 (ours)

Write m_k = Σ a_i g_i and v_k = Σ b_i g_i² with a_i = (1 − β1) β1^{k−i} and b_i = (1 − β2) β2^{k−i} > 0. Cauchy-Schwarz on a_i g_i = (a_i/√b_i)(√b_i g_i):

m_k² ≤ (Σ a_i²/b_i)(Σ b_i g_i²) = S_k v_k,  S_k = (1 − β1)²/(1 − β2) · Σ_{n<k} ρ^n = K² (1 − ρ^k),  ρ = β1²/β2 < 1.

So |m_k|/√v_k ≤ K √(1 − ρ^k). Restoring the corrections,

|Δ_k| ≤ K · √((1 − ρ^k)(1 − β2^k)) / (1 − β1^k).

The last factor is at most 1: with a = β1^k and b = β2^k (so ρ^k = a²/b),

(1 − a)² − (1 − a²/b)(1 − b) = b − 2a + a²/b = (√b − a/√b)² ≥ 0. ∎ (bound)

Equality in Cauchy-Schwarz needs g_i ∝ a_i/b_i ∝ (β2/β1)^i. For this sequence |Δ_k| equals the finite-k bound, whose factor tends to 1 as k → ∞. So K is the supremum. ∎ (For β1 = 0, K = 1/√(1 − β2), approached by a single spike after a long silence.)

ε > 0 only enlarges the denominator, so the bound survives; invariance does not.

**Proof idea for the prose.** Numerator and denominator are built from the same gradients with different weights. Cauchy-Schwarz says a weighted sum cannot exceed the weighted root mean square by more than a factor fixed by how different the two sets of weights are.

### 4.4 What the constant means

| β1, β2 | K | the paper's figure |
| --- | --- | --- |
| 0.9, 0.999 | 7.27 | 3.16 |
| 0.9, 0.99 | 2.35 | 1 |
| 0.9, 0.95 | 1.17 | 1 |
| 0, 0.999 | 31.6 | 31.6 |

(Ours. β2 = 0.95 is used by GPT-3 and others, [Zhang et al.](https://arxiv.org/pdf/2208.09632) p. 2.)

**Worked sequences** (ours, defaults), each after a long run of zeros:

| Nonzero gradients | \|Δ\| at the last one |
| --- | --- |
| one spike of any size | 3.16 |
| two equal | 4.25 |
| 5 equal | 5.80 |
| 10 equal | 6.53 |
| 12 equal (maximum) | 6.57 |
| 20 equal | 6.24 |
| 50 equal | 4.50 |
| growing by β2/β1 = 1.11 per step, long run | 7.27 |

So 7.27 itself needs geometric growth, which is artificial, but 6.6 needs only a coordinate that wakes up and stays steady.

### 4.5 Invariance at the level of the whole trajectory

On f(w) = Σ_j h_j w_j²/2 with ε = 0 and h_j > 0, **the path of w_j does not depend on h_j** (ours: induction, since the gradients of the two problems differ by the constant factor h_j). Computed: Adam, η = 0.01, from (1, 1) on diag(h, 1) takes 269 steps for h = 1, 100 and 10⁴ alike (with ε = 10⁻⁸). This is invariance to **diagonal rescaling of gradients**, not to reparametrisation of w: rotate the same quadratic by 45° and Adam needs **3306** steps instead of 269, AdaGrad (η = 0.5) 973 instead of 13, while gradient descent needs 653 both times, being rotation invariant (ours; ‖w‖ reduced by 1000).

## 5. Signal, noise and curvature

### 5.1 Noise shortens steps (ours)

Let g_i be independent with mean ḡ and variance σ², and let β2 be close enough to 1 that v̂_k ≈ E g² = ḡ² + σ². For large k, E m_k = ḡ and Var m_k = σ² (1 − β1)/(1 + β1). Hence

E Δ ≈ r/√(1 + r²),  E Δ² ≈ (r² + (1 − β1)/(1 + β1))/(r² + 1),  r = ḡ/σ.

This is an approximation in β2 (it replaces a random denominator by its mean), confirmed by simulation to three decimals at β2 = 0.999:

| r = mean/noise | mean step / η | rms step / η |
| --- | --- | --- |
| 0 | 0 | 0.23 |
| 0.1 | 0.10 | 0.25 |
| 0.5 | 0.45 | 0.49 |
| 1 | 0.71 | 0.73 |
| 3 | 0.95 | 0.95 |

The paper calls m̂/√v̂ the "signal-to-noise ratio" "with a slight abuse of terminology" and calls the resulting shrinkage near an optimum "a form of automatic annealing" (p. 3). The annealing stops at 0.23 η: it does not go to zero.

What the division throws away: a coordinate with a large steady gradient and one with a tiny steady gradient move equally far.

### 5.2 v is a second moment, not a Hessian

- E g_j² = (E g_j)² + Var g_j mixes signal and noise and has units of gradient squared. H_jj has units of loss per w². Adam divides by the **square root**, which the paper calls "more conservative" than natural gradient (p. 5).
- The paper links v̂ to the diagonal of the Fisher information (p. 5, after Pascanu and Bengio). The Fisher takes labels sampled from the model. Using observed labels gives the **empirical Fisher**, which does not in general carry second-order information ([Kunstner, Balles and Hennig](https://arxiv.org/pdf/1905.12558), p. 1). See `mle`.
- Example (ours, the quadratic above): the Newton step divides g_1 = 100 w_1 by 100. Adam divides it by about 100 |w_1|. They agree on the scale 100 and differ by the distance |w_1|, which Adam's step ignores.

## 6. Failure of convergence

### 6.1 The one-dimensional counterexample

**Setting.** x ∈ [−1, 1] with projection Π after each step. Stochastic gradient g = C with probability 1/3, else −1, with C > 2. So f(x) = E[g] x = ((C − 2)/3) x is increasing, minimised at x = −1.

**Claim** (ours, standard). Adam with β1 = β2 = 0 and ε = 0 moves x by −η sign(g), whose mean is +η/3: uphill.
**Proof.** m_k = g_k, v_k = g_k², so Δ_k = sign(g_k). E Δ = 1/3 − 2/3 = −1/3, and the step is −ηΔ. ∎
If 2/η is an integer and x starts on the grid, x is a birth-death chain that goes up with probability 2/3 and down with 1/3, so in the long run P(x = 1 − nη) ∝ 2^{−n}: it sits within a few steps of the **worst** point. C can be as large as we like and changes nothing, because its size was divided out. SGD with a small step goes to −1.

This is the sharpest form of "the ratio is not an unbiased gradient": E[g/|g|] and E[g]/√(E g²) need not be proportional to E g by a positive constant common to all coordinates, and the ratio of expectations is not the expectation of the ratio. Reddi's deterministic and stochastic constructions (their Theorems 1-3, pp. 4-5) do the same with memory: any constants β1 < √β2 admit such a problem (appendix A proves the simplest, β1 = 0 with memory in v).

### 6.2 The error in the proof

The Adam regret proof needs Γ_{k} = √v_k/η_k − √v_{k−1}/η_{k−1} ≥ 0, that the inverse step size never decreases. It holds for SGD with η/√k and for AdaGrad, and can fail for an exponential average: after a large gradient, v decays ([Reddi](https://arxiv.org/pdf/1904.09237) pp. 4-5 and Appendix D). The claimed theorem (Adam Theorem 4.1, p. 4: O(√T) regret for convex losses, with η_k = η/√k and β1 decayed as β1 λ^{k−1}) is therefore false.

### 6.3 AMSGrad

v̂_k = max(v̂_{k−1}, v_k), step −η_k m_k/√v̂_k (their Algorithm 2, p. 5; no bias correction). The inverse step size now never decreases. **Theorem 4** (p. 6): with η_k = η/√k, β1k ≤ β1, γ = β1/√β2 < 1, feasible set of diameter D∞ and gradients bounded by G∞,

R_T ≤ D∞²√T/(η(1 − β1)) Σ_j v̂_{T,j}^{1/2} + D∞²/(1 − β1)² Σ_k Σ_j β1k v̂_{k,j}^{1/2}/η_k + η√(1 + log T)/((1 − β1)²(1 − γ)√(1 − β2)) Σ_j ‖g_{1:T,j}‖_2.

With β1k = β1 λ^{k−1} this is O(√(T log T)) at worst (Corollary 1). Appendix B proves the β1 = 0 case in full. History: [Tran and Phong](https://arxiv.org/pdf/1904.03590) (2019) found a gap in the first version of this proof as well (the β1k were treated as equal) and report that Reddi et al.'s 19 April 2019 revision, the arXiv version cited here, fixes it (their p. 2).

AMSGrad's price: one more array of d numbers, and one unrepresentative large gradient lowers that coordinate's step for ever.

### 6.4 The reply: order of quantifiers

Reddi et al. choose the problem **after** (β1, β2). Practice fixes the problem and then tunes. [Zhang et al.](https://arxiv.org/pdf/2208.09632), **Theorem 3.1** (p. 6): for a finite sum of n functions with Lipschitz gradients, f bounded below, Σ_i ‖∇f_i‖² ≤ D1 ‖∇f‖² + D0, random reshuffling, η_k = η_1/√(nk) per epoch, β1 < √β2 < 1 and β2 at least a threshold γ1(n),

min_{k≤T} E min{√(2 D1 d / D0) ‖∇f‖², ‖∇f‖} = O(log T/√T) + O(√D0).

- So in general Adam reaches only a **neighbourhood** of a critical point; if D0 = 0 (all f_i stationary together) it reaches critical points (Corollary 3.2). The O(√D0) term shrinks as β2 → 1.
- The threshold has 1 − β2 ≲ (1 − β1^n)/(n²ρ_traj), where ρ_traj depends on the trajectory (worst case n^{2.5}). Sufficient, not necessary.
- **Proposition 3.3** (p. 7): for small β2 there is a function in the same class on which Adam diverges, so large β2 is needed.
- Their Algorithm 1 initialises m and v from full gradients in place of bias correction (p. 4); appendix G treats the corrected form.
- Their example: f_0 = n x, f_i = −x for i > 0 on x ≥ −1, the same mechanism as 6.1.
- Do not write "Adam converges with default β" for every problem.

## 7. Decoupled weight decay

### 7.1 Penalty against decay

With SGD, adding (λ'/2)‖w‖² to the loss gives w − η(g + λ'w) = (1 − ηλ')w − ηg, so it is decay at rate λ = ηλ' (Proposition 1, p. 2 of [AdamW](https://arxiv.org/pdf/1711.05101)). With a preconditioner it gives w − ηP^{−1}g − ηλ'P^{−1}w: the **shrinkage is preconditioned too**. In Adam the penalty's gradient enters m and v, so weights with large historical gradients are decayed less (p. 3).

- **Proposition 2** (p. 3): if the step is −ηMg with M not a multiple of I, no penalty coefficient reproduces w ← (1 − λ)w − ηMg. Proof: matching both for all w needs ηλ'M = λI.
- **Proposition 3** (p. 4): for a *fixed* diagonal M = diag(1/s_j), decay at rate λ equals the penalty (λ/(2η)) Σ_j s_j w_j². Proof: its gradient times ηM_jj is λ w_j. So relative to L2, decoupled decay penalises coordinates with large gradient scale more. Adam's M changes each step, so this is intuition only (their p. 4).

**AdamW** (Algorithm 2, p. 3):  w_k = w_{k−1} − s_k (η m̂_k/(√v̂_k + ε) + λ w_{k−1}), with s_k the schedule multiplier; m and v see the loss gradient only.

**PyTorch** ([`adam.py`](https://github.com/pytorch/pytorch/blob/main/torch/optim/adam.py), [docs](https://docs.pytorch.org/docs/main/generated/torch.optim.AdamW.html), main branch, read 2026-12-29):

```python
if decoupled_weight_decay:
    param.mul_(1 - lr * weight_decay)
else:
    grad = grad.add(param, alpha=weight_decay)   # L2 inside Adam
```

`AdamW(lr=1e-3, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.01)`. So one step shrinks by 1 − η λ_torch, with η the current scheduled rate; `torch.optim.Adam(weight_decay=...)` is the L2 form. Converting: λ_paper = η λ_torch.

### 7.2 Worked example: a weight with no data gradient (ours)

w starts at 1, loss gradient 0, η = 0.001. L2 inside Adam sees the gradient λw, whose size the normalisation removes: each step is about η towards zero **whatever λ is**.

| steps | L2 in Adam, λ = 10⁻² | L2 in Adam, λ = 10⁻⁴ | AdamW (PyTorch), λ = 10⁻² |
| --- | --- | --- | --- |
| 100 | 0.90 | 0.90 | 0.9990 |
| 500 | 0.56 | 0.56 | 0.9950 |
| 1000 | 0.26 | 0.26 | 0.9901 |

This is the theorem of section 4 applied to the penalty: scaling λ scales the whole gradient sequence.

### 7.3 Evidence

26-layer Shake-Shake ResNet, CIFAR-10. Figure 2 (p. 6, 100 epochs): over a grid of learning rate and decay, AdamW's good region is separable in the two, Adam with L2 is not, and Adam's best runs with λ > 0 are about no better than with λ = 0 (p. 7). The abstract's claim is a **15% relative** improvement in test error (p. 1); also shown on ImageNet32×32. The paper also finds that the best λ shrinks as the number of updates grows (p. 2), and that a schedule multiplier still helps an adaptive method. Scope: image classification only, as the authors say (p. 9).

## 8. Warmup

### 8.1 What is done

Linear warmup: η_k = η min(1, k/T_w), then decay. [Vaswani et al.](https://arxiv.org/pdf/1706.03762) (p. 7): d_model^{−0.5} min(k^{−0.5}, k T_w^{−1.5}) with T_w = 4000, Adam with β = (0.9, 0.98), ε = 10⁻⁹. For SGD at large batch, [Goyal et al.](https://arxiv.org/pdf/1706.02677): at B = 8192, ImageNet top-1 error 24.84 without warmup and 23.74 with gradual warmup (`sgd` has the table).

### 8.2 The first Adam steps (ours)

At k = 1, m̂_1 = g_1 and v̂_1 = g_1², so Δ_1 = g_1/(|g_1| + ε): **every coordinate with a gradient well above ε moves by exactly η**, on the evidence of one batch. ‖w_1 − w_0‖ = η√d: for d = 124 million and η = 10⁻³ that is 11.1. On pure noise the root mean square of Δ_k is

| k | 1 | 2 | 5 | 10 | 20 | 50 and later |
| --- | --- | --- | --- | --- | --- | --- |
| rms Δ | 1.00 | 0.71 | 0.45 | 0.33 | 0.26 | 0.23 |

So Adam's steps are about four times larger at the start than the same noise gives later, before anything about the loss surface is considered.

### 8.3 Rival accounts

1. **Variance of the adaptive rate** ([Liu et al.](https://arxiv.org/pdf/1908.03265), pp. 2-5). Early on 1/√v̂ rests on few samples; at k = 1, with Gaussian gradients, 1/|g| has divergent variance. Evidence: removing warmup raises a Transformer's training loss on IWSLT'14 De-En from about 3 to about 10 (p. 2, Figure 1); freezing the weights for 2000 steps while collecting v ("Adam-2k") also fixes it. **RAdam** multiplies the step by r_k (appendix C).
   - Caveat ([Ma and Yarats](https://arxiv.org/pdf/1910.04209), section 3): RAdam is four momentum steps followed by a fixed warmup; numerator and denominator are strongly correlated, so the variance of 1/√v̂ alone says little about the step (at k = 1 the step is exactly ±η). Their explanation is the size of the early updates. A linear warmup over 2/(1 − β2) steps (2000 at default), with no tuning, performs much like RAdam in their tests.
2. **Post-norm gradients** ([Xiong et al.](https://arxiv.org/pdf/2002.04745), pp. 4-6). At initialisation, in the Post-LN Transformer the expected gradients near the output layer are large and do not shrink with depth (Theorem 1: O(d√(ln d)) against O(d√(ln d/L)) for Pre-LN, L layers). On IWSLT'14, Adam without warmup scores BLEU 8.45 against about 34 with it; **SGD without warmup scores near 0** (pp. 4-5), so "the benefit of the warm-up stage may be not for a particular optimizer". Pre-LN trains without warmup (pp. 7-8), and with Pre-LN, RAdam and Adam differ little.
3. **Curvature** ([Gilmer et al.](https://arxiv.org/pdf/2110.04369), abstract): early trajectories start in regions of high curvature where only small steps are stable; warmup lets them move to flatter ones. Murphy gives this account (p. 296). Mostly SGD with momentum.
4. **Early update size in GPT training** ([Kosson, Messmer and Jaggi](https://arxiv.org/pdf/2410.23922), NeurIPS 2024; GPT-2 124M, AdamW, β2 = 0.95, batch 480). Not warming up leaves a permanent gap (p. 3, Figure 1). Three causes (p. 1): β1 bias correction inflates the early ‖Δ‖₂; early updates are large relative to the initial weights; early gradients are highly correlated, so the effective batch is small. Removing the first two reduces but does not remove the benefit (p. 6).
5. **Large batches** (SGD): the linear scaling rule breaks early in training, when the network changes fast ([Goyal](https://arxiv.org/pdf/1706.02677) p. 3).

Write: these are not exclusive, and no single account is established.

## 9. Evidence

### 9.1 Language models and rare classes

[Kunstner et al.](https://arxiv.org/pdf/2402.19449) (2024). GPT2-Small on WikiText-103: SGD makes little or no progress on the rarest tokens, Adam progresses on all groups (p. 2, Figure 1). The same gap appears in CNNs and ViTs on vision data **made** heavy-tailed, and in a linear softmax model, with full-batch training too, so batch noise is not the cause (pp. 3-4). Sign descent behaves like Adam; upweighting rare classes helps SGD. **Theorem 3** (p. 8), in a toy setting where every sample of class c is the basis vector e_c with frequency π_c: gradient flow gives loss Θ(1/(π_c t)), continuous-time sign descent Θ(e^{−ct}) for every class. Their limits (pp. 8-9): toy theorem, training loss only, not the only cause.

The mechanism in one line: a rare class's parameters get small, infrequent gradients, and normalisation undoes the smallness. This is AdaGrad's original motivation.

Earlier evidence in the Adam paper: on IMDB bag-of-words logistic regression, AdaGrad and Adam are far ahead of SGD with Nesterov momentum (pp. 5-6). In its CNN experiment v̂ fell to the level of ε and gains over momentum SGD were marginal (p. 7).

### 9.2 Generalisation: a dispute about tuning

- **Against adaptive methods.** [Wilson et al.](https://arxiv.org/pdf/1705.08292) (2017): a constructed overparameterised separable problem where AdaGrad, RMSProp and Adam reach test error near 1/2 and SGD reaches 0; and on four networks, adaptive methods generalise worse with the step size and its decay tuned. CIFAR-10 test error (p. 7): SGD 7.65 ± 0.14, heavy ball 7.74, RMSProp 9.60, Adam 9.78, AdaGrad 11.34, Adam at default 12.02. War and Peace test loss: SGD 1.212, Adam 1.229.
- **The reply.** [Choi et al.](https://arxiv.org/pdf/1910.05446) (2019): Adam with tuned hyperparameters can imitate momentum SGD, so it should never be worse; with β1, β2, ε and the schedule tuned too, it is not (pp. 1, 7, Figure 3, which reproduces Wilson's gap and then closes it). On a Transformer for LM1B, Adam needs 60% of momentum's steps to the target error (p. 7). ε had to be tuned over about ten orders of magnitude across workloads. Limits: batch size held fixed; large tuning budgets.
- Write: the gap is a statement about a tuning protocol, not only about an algorithm.

### 9.3 Matrix preconditioners

[AlgoPerf, first competition](https://arxiv.org/pdf/2502.15015) (Kasimbeg et al., ICLR 2025), time to a target metric on eight workloads: Distributed Shampoo won the external-tuning track, about **28% faster** on average than the NadamW baseline, but only about 2% faster than the second-place submission (pp. 2, 6). The winner of the self-tuning track was a schedule-free AdamW. Caveats: implementations, not ideas, are compared; targets and runtime budgets are informative (p. 10).

## 10. Variants and when each is right

### 10.1 RMSProp, AMSGrad, RAdam

Above. AdaMax replaces √v by u_k = max(β2 u_{k−1}, |g_k|), with |Δ| ≤ 1 (Adam p. 9; the bound there is for the uncorrected ratio with α/(1 − β1^k) as the rate).

### 10.2 Adafactor

[Shazeer and Stern](https://arxiv.org/pdf/1804.04235). For an n × m weight matrix, keep only the row sums R and column sums C of the squared-gradient average and take V̂_{ab} = R_a C_b / Σ_a R_a. This is the best rank-one nonnegative fit in generalised KL divergence (Lemma 1, p. 3); memory n + m. It drops momentum (β1 = 0), clips each tensor's update to root mean square d = 1, uses β2 = 1 − k^{−0.8}, and scales η by the root mean square of the weights (pp. 4-6, 8). Credit: Gupta, Bengio and Weston 2014 had averaged AdaGrad accumulators across embedding vectors (p. 3).

Their diagnosis is the flip side of section 4: with β2 = 0.999, v is out of date and the root mean square of g/√v̂ strays far from 1 (p. 5, Figure 1); with β2 = 0.9 it stays near 1 but quality drops.

WMT'14 En-De BLEU (Table 2, p. 7): Adam with warmup 25.4 (B), without momentum 25.6 (A), factored 25.4 (C); no warmup: 23.1 (B), 0.1 (A), 0.2 (C), and with clipping 21.5 (H).

### 10.3 Shampoo

[Gupta, Koren and Singer](https://arxiv.org/pdf/1802.09568). For W ∈ R^{n×m} with gradient G_k: L_k = L_{k−1} + G_k G_kᵀ, R_k = R_{k−1} + G_kᵀ G_k, W_k = W_{k−1} − η L_k^{−1/4} G_k R_k^{−1/4} (Algorithm 1, p. 3; L_0 = εI). It is a Kronecker-factored approximation to **full-matrix AdaGrad**: memory n² + m² in place of (nm)², matrix roots costing O(n³ + m³). Being non-diagonal, it can handle correlations a diagonal method cannot, as in the rotated quadratic of 4.5. Convex regret O(√T) (Theorem 7, p. 6). Practical versions add momentum and refresh the roots every many steps (not opened).

### 10.4 Table

State for one 4096 × 4096 weight in FP32 (ours; excludes weights and gradient).

| Method | Right choice when | State | Cost or risk | Source |
| --- | --- | --- | --- | --- |
| SGD with momentum | coordinate scales are similar (e.g. normalised CNNs), tuned budget available | 67 MB | slow on rare classes | Wilson p. 7; Kunstner p. 3 |
| AdaGrad | convex, sparse features | 67 MB | steps only shrink | Duchi p. 2125 |
| RMSProp | historical baseline, non-stationary | 67 MB (no momentum) | start-up bias | slides p. 29 |
| Adam / AdamW | default for transformers; scales differ; sparse or heavy-tailed gradients | 134 MB | no general convergence; tune η, then ε and β2 | Kunstner; Choi |
| AMSGrad | a guarantee for convex online losses is needed | 201 MB | step never recovers from a spike | Reddi pp. 5-6 |
| RAdam | warmup needed and no tuning wanted | 134 MB | equals a fixed warmup | Ma and Yarats |
| Adafactor | memory limits optimiser state | 33 KB (no momentum) | needs clipping; assumes rank-one scales | Shazeer pp. 3-7 |
| Shampoo | large training runs where steps saved repay the linear algebra | 134 MB statistics, plus stored roots | complex, many settings | AlgoPerf pp. 2, 6 |

Thresholds with sources: keep β1 < √β2 (Reddi Theorem 2; Zhang Theorem 3.1); raise β2 when training is erratic (Zhang p. 3); warmup of about 2/(1 − β2) steps as an untuned start (Ma and Yarats); Pre-LN lessens the need (Xiong p. 7). Also name, without detail: Lion (sign of a momentum), Yogi, ADOPT (normalises by the previous v; Murphy p. 301; not opened).

## 11. Limits and open questions

- **Noise steps do not vanish.** Δ is about 0.23 in rms on pure noise however small the noise. On f = w²/2 with gradient noise variance σ² and constant η, the stationary spread of w is close to **√(ησ/2)** (ours: momentum SGD with step η/σ, using `sgd` section 8.4; simulated at σ = 1: η = 0.1: 0.221 against 0.224; 0.01: 0.0706 against 0.0707; 0.001: 0.0223 against 0.0224). Curvature h gives √(ησ/(2h)). So decay η (`sgd` section 5).
- Invariance is to diagonal gradient scaling only; rotations and reparametrisations are not covered (4.5).
- ε breaks invariance and can dominate (Adam p. 7; Choi).
- The ratio is biased: section 6. Convergence needs large β2 and, in general, reaches a neighbourhood.
- Which minimiser is found, and test error, are not covered by any of this.
- Open: why warmup is needed; why Shampoo-like methods help in networks; a convergence theory at default settings for realistic networks.

## 12. Appendices for the chapter

### A. The periodic counterexample (Reddi Theorem 1, pp. 4, 10-11; proof simplified, ours)

Losses on [−1, 1]: f_k(x) = g_k x with g_k = C, −1, −1, repeating, C > 2. The best fixed point is −1, with loss 2 − C per period. Take β1 = 0, β2 = 1/(1 + C²), no bias correction, ε = 0, and x_k = Π(x_{k−1} − η_k g_k/√v_k), η_k = η or η/√k.

**Claim.** After finitely many periods every period starts at x = 1, and each then adds at least 2C − 4 to the regret.

**Proof.** Note 1 − β2 = C²β2. Since g² ≤ C² and v_0 = 0, always v ≤ C². In one period let v_a, v_b, v_c be the three values.
- v_a ≥ (1 − β2) C², so C/√v_a ≤ 1/√(1 − β2).
- v_b = β2 v_a + (1 − β2) ≤ β2 C² + (1 − β2) = 2(1 − β2).
- v_c = β2 v_b + (1 − β2) ≤ (1 − β2)(1 + 2β2) ≤ 1.4(1 − β2), since C > 2 gives β2 < 1/5.

Let x be the point at the start of the period, d the size of the first (downward) move and u_b, u_c the two upward moves before projection. Projection gives x_a ≥ x − d and then x_end = min{1, x_a + u_b + u_c} ≥ min{1, x − d + u_b + u_c}.
- Constant η: u_b + u_c − d ≥ (1/√2 + 1/√1.4 − 1) η/√(1 − β2) ≥ 0.55 η.
- η/√k, period starting at step s: with D = η/√(s(1 − β2)) ≥ d, u_b + u_c − d ≥ D (√(s/(2(s+1))) + √(s/(1.4(s+2))) − 1) ≥ 0.3 D for s ≥ 4, and Σ 1/√s over these s diverges.

So x reaches 1 and, being clipped there, stays 1 at the end of every later period. Such a period costs C·1 − x_a − x_b ≥ C − 2, against 2 − C for x = −1. The difference is 2C − 4 > 0, so R_T/T does not tend to 0. ∎

Checks (ours): C = 3 gives regret 2.001 per period. With β = (0.9, 0.999) on the same C = 3 sequence Adam converges to −1: the problem must be chosen after β2. AMSGrad with β2 = 0.1 converges to −1.

### B. AMSGrad's regret bound without momentum (proof ours, after Reddi Theorem 4)

f_k convex on a box of side D∞ (each coordinate), x_k = Π(x_{k−1} − η_k g_k/√v̂_k), η_k = η/√k, β1 = 0. In one coordinate:

**Claim.** R_T ≤ D∞² √(T v̂_T)/(2η) + η √(1 + log T) ‖g_{1:T}‖_2 / (2√(1 − β2)). Sum over coordinates.

**Proof.** Convexity: f_k(x_{k−1}) − f_k(x*) ≤ g_k (x_{k−1} − x*). Projection onto an interval only brings x closer to x*, so (x_k − x*)² ≤ (x_{k−1} − x* − η_k g_k/√v̂_k)². Expanding and rearranging,

g_k(x_{k−1} − x*) ≤ (√v̂_k/(2η_k)) [(x_{k−1} − x*)² − (x_k − x*)²] + η_k g_k²/(2√v̂_k).

(Skip steps with v̂_k = 0: g_k = 0 there.) Sum. **First term:** since √v̂_k/η_k never decreases (this is where the maximum is used), summation by parts bounds it by D∞² √v̂_T/(2η_T). **Second:** v̂_k ≥ v_k ≥ (1 − β2) g_k², so the term is at most η |g_k|/(2√(k(1 − β2))). Cauchy-Schwarz with Σ 1/k ≤ 1 + log T finishes. ∎ Checked on 200 random sequences.

For Adam the first step of the last paragraph fails: √v_k/η_k can fall, and the telescoping leaves terms of the wrong sign.

### C. RAdam's variance rectification (Liu pp. 4-6)

Assume g_i i.i.d. N(0, σ²). Approximate the exponential average by a simple average of ρ_k values with the same centre of mass: ρ_k = 2/(1 − β2) − 1 − 2kβ2^k/(1 − β2^k), which goes from 1 to ρ_∞ = 2/(1 − β2) − 1 = 1999. Then ψ² = 1/v̂ is approximately scaled inverse chi-squared: E ψ² = ρ/((ρ − 2)σ²), Var ψ² = 2ρ²/((ρ − 2)²(ρ − 4)σ⁴) for ρ > 4. First order (delta method):

Var ψ ≈ Var ψ²/(4 E ψ²) = ρ/(2(ρ − 2)(ρ − 4)σ²),

decreasing in ρ like 1/(2ρσ²). To give step k the variance of the late steps, multiply by r_k = √((ρ_k − 4)(ρ_k − 2)ρ_∞/((ρ_∞ − 4)(ρ_∞ − 2)ρ_k)). While ρ_k ≤ 4 (k ≤ 4), step with m̂ alone. The approximation is loose at the start (ours: at ρ = 6, 0.375 against a sampled 0.174) and exact to 1% by ρ = 500.

| k | 5 | 10 | 100 | 1000 | 2000 | 4000 | 10000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RAdam r_k | 0.017 | 0.049 | 0.215 | 0.645 | 0.828 | 0.962 | 1.000 |
| linear, T_w = 2000 | 0.003 | 0.005 | 0.05 | 0.5 | 1 | 1 | 1 |

### D. Decoupled decay

The one-line proofs of section 7.1.

## 13. Check-yourself ideas (with answers)

1. The loss is multiplied by 100. What changes for SGD and for Adam? (SGD's steps grow 100 times; Adam's do not, except through ε; with L2 inside Adam the balance between data and penalty changes.)
2. A token's embedding receives no gradient for 10⁵ steps, then a steady gradient for 12. How far can one step move it, in units of η, at default β? (6.57; bias correction is long over.)
3. A coordinate's gradient has mean 0.5σ. Mean and rms step? (0.45η, 0.49η.)
4. New setting: you change β2 to 0.95 to follow a recent language-model recipe. What is the largest possible step? (1.17η.)
5. A colleague raises `Adam(weight_decay=...)` from 10⁻⁴ to 10⁻² and unused weights decay no faster. Why? (Invariance.) What does AdamW do? (Shrinks by 1 − ηλ.)
6. Your loss has strongly correlated parameters. Does Adam's invariance help? (No: rotated quadratic, 269 → 3306 steps; a matrix preconditioner can.)
7. In 6.1 let C = 100. Which way does Adam with β = 0 go? SGD? (Still uphill; downhill.)
8. Why does Appendix B's proof fail for Adam? (Γ can be negative.)

## 14. Figures (`public/figures/adam/`)

Cropped and rearranged from the source PDFs for a 390 px screen. Their α is our η, θ or x our w, t our k. Only the Adafactor and Shampoo sections lack a figure.

1. `rare-classes.webp` (section 9.1). "Training loss by token frequency, GPT2-Small on WikiText-103: under SGD the rarest tokens (yellow) barely move, under Adam every group falls. Kunstner et al. (2024), Figure 1c-d."
2. `adaptive-generalisation.webp` (9.2). "VGG on CIFAR-10, training and test error: with only the step size and its decay tuned, adaptive methods test worse than SGD. Wilson et al. (2017), Figure 1."
3. `tuning-ranking.webp` (9.2). "The same gap (top left) closes when more hyperparameters are tuned. Choi et al. (2019), Figure 3." Their γ is momentum. Small text at 390 px: give it full width.
4. `decay-grid.webp` (7.3). "Test error over learning rate and decay coefficient: Adam with an L2 penalty (top) has a tilted, poor valley; AdamW (bottom) a better one aligned with the axes. Loshchilov and Hutter (2019), Figure 2, bottom row." Their decay is not multiplied by the rate.
5. `warmup-gpt2.webp` (8.3). "GPT-2 with AdamW: warmup schedules, final validation loss against peak rate, training loss, and the size of the update, which without warmup (black) spikes at the start. Kosson et al. (2024), Figure 1."
6. `adam-vs-amsgrad.webp` (6.3). "A one-dimensional convex problem with a rare large gradient, β = (0.9, 0.99): Adam's average regret stays positive and its iterate sits at the worst point, +1; AMSGrad goes to −1. Panels: online regret, online iterate, stochastic iterate. Reddi et al. (2018), Figure 1." Their problem: slope 1010 once in 101 steps, else −10.

No interactive figure exists. Worth building (not required): one coordinate, a user-drawn gradient sequence, showing m̂, √v̂ and Δ against the lines 1, 3.16 and 7.27.

## 15. What is not verified

- Not opened: Jacobs 1988, Riedmiller-Braun 1993, Hanson-Pratt 1988, Gupta-Bengio-Weston 2014, Pascanu-Bengio, Dozat (NAdam), Balles and Hennig (downloaded, unused: `balles17`), ADOPT, Lion, Yogi, Muon.
- Adafactor and RMSProp slides were read from the text layer; the slide formula is garbled there and was reconstructed from the words around it.
- AlgoPerf figures are from the arXiv version; per-workload table read as text only.
- Shampoo's experiments were not read; no number is taken from them.
- The claim "Adam is the default for transformers" rests on the sources' own statements (Kunstner p. 1), not a survey.
- Kosson's loss values were read from a plot and are not quoted.

## 16. Source folders

Under `library/papers/`: adam, amsgrad, adam-converge, adamw, radam, prenorm, kunstner24, adagrad, mcmahan10, rmsprop, adafactor, shampoo, wilson17, choi19, algoperf25, kosson24, mayarats19, gilmer21, tranphong19, kunstner-fisher, attention, goyal17, balles17 (unused), torch-adamw (`adam.py`, `adamw.py`). All added to `tools/sources.py`. Book: pml-book.

Computation: `python3 book/packs/adam-check.py` (numpy, seed 0, a few minutes at most). The writer should turn it into `checks/adam.py`.

## Textbook pages from the old plan

PDF pages, as printed by `tools/sources.py page`.

- Murphy `pml-book`, section 8.4.6, pp. 328-331, and warmup on p. 326: standard account.
