# Source pack: `gradients`

Pages are printed pages unless marked "PDF p.". **Ours** marks a derivation or number made for this pack: check it, and do not present it as a new result (all of them are standard or elementary).

## 0. Assignment

**The one question:** *To lower one number that depends on a million others, which way should they all move, and what does it cost to find out?*

**Order of ideas** (each answers the question the last one raised):

1. One loss, many parameters. Nudging them one at a time costs one run of the model per parameter. *What would the slopes buy us?*
2. A differentiable function is locally linear, so the n slopes predict the effect of every small move at once. *Which move is best?*
3. **Main result:** the steepest-descent direction, once a norm has fixed what "same size" means. *Which norm, then?*
4. The norm is a choice: units, rescaled parameters, curvature, distributions. *How far along the chosen direction?*
5. First order is only local; a Lipschitz gradient gives a safe step. *Must we have the exact gradient? Could we just probe?*
6. Probing: finite differences fail in floating point and cost n+1 runs; random directions are unbiased but slow by about a factor n. *Then how is the gradient computed?*
7. Chain rule in reverse costs a small constant times one run, independently of n. *What is the catch?*
8. Memory: the forward values must be kept or recomputed. *What if the function has no derivative somewhere?*
9. Kinks and what frameworks return there. *And if the derivative is exact, is it useful?*
10. Long products of Jacobians vanish or explode. Limits.

**Metadata.** Tier **full** (3,000+ words, all six depth moves). `src/graph.ts`: title "Gradients"; question "Which change to a parameter lowers a scalar loss fastest locally?"; gist "The negative gradient is the direction of steepest local decrease under Euclidean distance."; needs `shapes`, `dot`, `matmul`; in `part0`. Needed by `chain`, `curvature`, `sgd`, `logistic`, `metric-learning`, `boosting`, `backprop`, `activations`, `accumulation`, `policy-gradients`. `book/chapter-plans/gradients.md` line 727: "Connect directional slopes to steepest ascent. Chain composes derivatives."

**Neighbours own these; give only the result needed and link.** Of these only `dot`, `matmul`, `precision`, `loss-scaling`, `checkpointing` have chapter files today; the rest are graph entries, so link by id and promise nothing about their content beyond the graph gist.
- `dot`: length against alignment. `matmul`: matrix shapes and cost.
- `chain`: composition of Jacobians, Jacobian-vector products. `backprop`: reverse mode on a general graph with shared nodes, the worked backward pass of a network.
- `curvature`: Hessian, conditioning, zigzag. `momentum`, `adam`: update rules. `sgd`: sampled gradients, step-size schedules, stochastic approximation.
- `checkpointing`: segment choice for real models. `activations`: saturation. `initialisation`: variance of signals and gradients across layers. `residual`: skip paths. `precision`, `loss-scaling`: number formats.

**Main result candidate:** Theorem 1 (§2.1). **Second centrepiece:** the cheap gradient principle (§2.5). Do not let the second swallow `backprop`: count costs for a chain of matrix layers, and leave the graph algorithm there.

### What must survive from the old chapter

- Section ids `hill`, `map`, `bill`, `probe`, `check` (titles may change). New sections may be added.
- Interactive `<Contours />` (`import Contours from "../Contours"`, file `src/Contours.tsx`; do not edit). It shows contours of L = x² + 2y², start (2,1), a slider subtracting a ∈ [0,3] in steps of 0.25 from **each** coordinate, predicted loss 6 − 8a, actual loss. Its caption says the line keeps the starting direction. `tools/browser.mjs` waits for "4.1875" at the initial a = 0.25 and "Actual loss 9" at a = 3, and captures `.contours`, so keep the component.
- `checks/gradients.py` asserts the worked numbers below (the finisher extends it).
- Source ids in use: `direction` (OpenStax Calculus 3 §4.6), `calculus` (D2L calculus). No prompt or recall item in `book/exercises/gradients.yaml` depends on this chapter's text.

Worked example (verified by that script):
- L = x² + 2y² at (2,1): L = 6, gradient (4,4). Move (−.25, 0): predicted −1, actual −0.9375. Move (−.25,−.25): predicted −2, actual −1.8125 (L = 4.1875). Move (−3,−3): predicted −24, actual +3 (L = 9 at (−1,−2)).
- Exact: L(w+(u,v)) − L(w) = 2xu + 4yv + u² + 2v². Halving a move halves the linear part and quarters the remainder.
- Move (.5,−.5) is perpendicular to g: predicted 0, actual +0.75.
- Along the slider, L(a) = 6 − 8a + 3a², smallest at a = 4/3, back to 6 at a = 8/3 (ours).
- The dashed line misses the minimum: the Euclidean steepest direction at a point need not point at the minimiser.

Old code block (torch `autograd.grad`, `moves @ g`) is fine to keep inside `<CodeOnly>`.

## 1. History and credit

- **1676, chain rule.** Leibniz used it in a memoir of 1676; L'Hôpital used it in 1696. Cite as [Schmidhuber 2015](https://arxiv.org/pdf/1404.7828), §5.5 ("chain rule (Leibniz, 1676; L'Hôpital, 1696)"). [Wikipedia](https://en.wikipedia.org/wiki/Chain_rule) adds that the 1676 calculation has a sign error (memoir itself not opened).
- **1847, gradient descent.** Cauchy, *Comptes Rendus* 25:536-538. Read through [Lemaréchal 2012](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-ismp/40_lemarechal-claude.pdf) (pp. 251-254), which quotes the French; Cauchy's note itself not opened. Motivation: astronomical orbit calculations, six unknowns. To solve equations he makes one non-negative function u (for a system, the sum of squares of the equations) and drives it down. With derivatives X, Y, Z he writes f(x−θX, y−θY, z−θZ) ≈ u − θ(X²+Y²+Z²) and offers three step rules: any small enough θ; θ chosen where the derivative in θ vanishes (exact line search); and, when u is already small, θ = u/(X²+Y²+Z²), which is where the linear model predicts u = 0. He promised a fuller paper that, as far as Lemaréchal knows, never appeared, and convergence is only sketched. So the first gradient method was for solving equations, not for fitting data.
- **1951, noisy slopes.** [Robbins and Monro](https://www.columbia.edu/~ww2040/8100F16/RM51.pdf), Ann. Math. Stat. 22:400-407. Problem: find the root of M(x) = α when only noisy measurements Y with mean M(x) are available. Iteration x_{n+1} = x_n + a_n(α − y_n) with Σa_n² < ∞ and a_n of order 1/n (their "type 1/n", so Σa_n = ∞); Y bounded; M monotone enough (their Theorems 1-2, pp. 401-404). Then E(x_n − θ)² → 0. It is root finding; applied to M = gradient it is the ancestor of SGD, which `sgd` owns. One sentence is enough here.
- **Forward mode: Wengert 1964** ("A simple automatic derivative evaluation program", CACM 7:463-464; **not opened**, paywalled). [Baydin et al. 2018](https://arxiv.org/pdf/1502.05767) §3.3: forward mode as a general method "was essentially discovered by Wengert"; an evaluation trace is still called a Wengert list. Ideas go back to the 1950s (Nolan 1953; Beda et al. 1959, via Baydin).
- **Reverse mode: many authors.**
  - Control theory had backward sensitivity recursions for staged and continuous systems: Kelley 1960, Bryson 1961, Dreyfus 1962, the Pontryagin adjoint ([Schmidhuber](https://arxiv.org/pdf/1404.7828) §5.5; [Baydin](https://arxiv.org/pdf/1502.05767) §3.3; none opened).
  - [Griewank 2012, "Who invented the reverse mode of differentiation?"](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-ismp/52_griewank-andreas-b.pdf) (pp. 389-400): "many incarnations" since the late 1960s "if not earlier". Ostrowski used it for chemical process models about five years before 1970 (published 1971); **Linnainmaa**, 1970 master's thesis in Helsinki (BIT paper 1976), used it to estimate accumulated rounding error, and did not present it as a way to get gradients cheaply (pp. 389-392). Linnainmaa 1970/1976 not opened.
  - **Speelpenning 1980**, [thesis](https://www.osti.gov/servlets/purl/5254402) (Illinois, supervised by C. W. Gear). Read pp. 1-4. Motivation: numerical methods needed derivatives, and "numerical differencing" costs n+1 evaluations. He notes it "has been postulated" that a hand-coded gradient need not cost more than a small number of evaluations independent of n, and builds a compiler (Jake) that takes Fortran and emits a gradient program meeting that bound (p. 4). Baydin: the first implementation that was actually automatic.
  - **Werbos**: 1974 thesis (preliminary neural-network discussion, its §5.5.1) and 1981/82 applications; Schmidhuber calls the 1981 one, to his knowledge, the first neural-network application of efficient backpropagation. Not opened.
  - Parker 1985 and LeCun 1985 found variants independently.
  - **Rumelhart, Hinton and Williams 1986**, [Nature 323:533-536](https://www.cs.toronto.edu/~hinton/absps/naturebp.pdf). Read in full. Did: stated the two-pass procedure for layered nets with squared error E = ½ΣΣ(y−d)² and sigmoid units (eqs. 1-7), update Δw = −ε ∂E/∂w (8) with momentum Δw(t) = −ε∂E/∂w(t) + αΔw(t−1) (9), and showed hidden units learning useful internal representations (mirror symmetry, family trees). Also noted that the forward unit states must be stored for the backward pass (p. 535, the recurrent case) and that local minima were rarely a serious problem in their tasks. Credit in the paper: Parker and LeCun as independent discoverers; no mention of Werbos or Linnainmaa. **So: they did not invent reverse differentiation; they made it matter for neural networks.** Baydin: the PDP group learned of Parker's work only after their own discovery.
- **The cost theorem.** Wolfe 1982 (quoted by Griewank p. 390): it is a misconception that a function of n variables and its gradient cost about (n+1) functions; with care the ratio is "usually 1.5". Baur and Strassen 1983 proved it for rational functions (factor 5 as quoted by [Kakade and Lee](https://arxiv.org/pdf/1809.08530), Theorem 2.1; counting argument in Morgenstern 1985; neither opened). Griewank developed it for general programs as the *cheap gradient principle*.
- **Non-smooth AD:** Kakade and Lee 2018; [Bolte and Pauwels 2019/2020](https://arxiv.org/pdf/1909.10300) (conservative fields).
- **Vanishing gradients:** Hochreiter's 1991 diploma thesis (German, not read) identified it, per Schmidhuber §5.9 ("cumulative backpropagated error signals either shrink rapidly, or grow out of bounds"); Bengio, Simard and Frasconi 1994 (**not opened**) analysed it dynamically; [Pascanu, Mikolov and Bengio 2013](https://arxiv.org/pdf/1211.5063) is the source used below.

Do not claim: that backpropagation was invented in 1986; that any single person invented reverse mode; that Cauchy was minimising a loss over data.

## 2. Setup and theory

Notation: parameters w ∈ ℝⁿ (n is the parameter count here; `book/notation.md` reserves B, N, d for batch, tokens, width, so say what n is). Loss L: ℝⁿ → ℝ. Gradient g = ∇L(w) = (∂L/∂w_1, …, ∂L/∂w_n). Move Δ. Step size η. Unit direction v.

**Differentiable at w** means there is g with L(w+Δ) = L(w) + gᵀΔ + o(‖Δ‖). All norms on ℝⁿ are equivalent, so this does not depend on the norm. The directional derivative along v is D_vL = lim_{t→0} [L(w+tv) − L(w)]/t = gᵀv. Warn: existence of all partial derivatives is weaker than differentiability. Example (standard): f = xy/(x²+y²), f(0,0)=0 has both partials 0 at the origin but equals ½ along the diagonal, so it is not even continuous.

A gradient has the shape of the weights: a float32 weight tensor has a float32 gradient of equal size.

### 2.1 Theorem 1: steepest descent for a chosen norm (main result)

Source: [Boyd and Vandenberghe, *Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), §9.4, pp. 475-479 (eqs. 9.23-9.25). Dual norm: ‖g‖_* = max{gᵀv : ‖v‖ ≤ 1} (§A.1.6).

**Statement.** Let L be differentiable at w and ‖·‖ any norm. Then
lim_{ε↓0} min_{‖v‖≤1} [L(w+εv) − L(w)]/ε = −‖∇L(w)‖_*,
and a normalised steepest-descent direction is any v* ∈ argmin_{‖v‖≤1} gᵀv.

**Proof** (ours, the uniform-remainder step makes Boyd's linearised statement exact). L(w+εv) − L(w) = εgᵀv + r(εv) with |r(Δ)|/‖Δ‖ → 0. Over ‖v‖ ≤ 1, |r(εv)|/ε → 0 uniformly. So the minimum of the quotient is min gᵀv + o(1) = −‖g‖_* + o(1). The minimum exists because the unit ball is compact. ∎

**Meaning.** The gradient is not by itself a direction of motion. It is the list of prices: gᵀv is what a move v costs per unit length. A direction appears only after a norm says which moves are of unit size. Conditions: differentiability at w; a statement about the limit ε → 0 only; nothing about finite steps or about the minimiser. If g = 0, every direction has zero first-order change (stationary point: minimum, maximum or saddle). The minimiser v* is unique for a strictly convex norm (ℓ_p with 1<p<∞), not for ℓ1 or ℓ∞.

**Cases** (verify against Boyd for ℓ2, P, ℓ1; ℓ∞ and ℓp are Hölder, ours):

| Unit ball | Dual norm | Direction v* (up to length) |
| --- | --- | --- |
| ℓ2 | ℓ2 | −g/‖g‖₂ |
| quadratic ‖v‖_P = √(vᵀPv), P ≻ 0 | √(gᵀP⁻¹g) | −P⁻¹g/√(gᵀP⁻¹g) |
| ℓ1 | ℓ∞ | −sign(g_i)e_i for one i with largest \|g_i\| (coordinate descent) |
| ℓ∞ | ℓ1 | −sign(g) (every coordinate moves equally; sign descent) |
| ℓp | ℓq, 1/p+1/q=1 | v_i ∝ −sign(g_i)\|g_i\|^{q−1} |

ℓ2 proof: Cauchy-Schwarz, gᵀv ≥ −‖g‖‖v‖, equality iff v is a non-negative multiple of −g. P: gᵀv = (P^{−1/2}g)ᵀ(P^{1/2}v), apply Cauchy-Schwarz. Change of coordinates (Boyd p. 476): steepest descent in ‖·‖_P is ordinary gradient descent in ū = P^{1/2}w.

**Worked comparison (ours)** at (2,1), g = (4,4), unit length in each norm, first-order drop per unit length = dual norm: ℓ2 drop 4√2 ≈ 5.66 along −(1,1)/√2; ℓ∞ drop 8 along (−1,−1); ℓ1 drop 4 along −e1 or −e2 (tie). With P = ∇²L = diag(2,4): drop √(16/2+16/4) = √12, direction −(2,1)/√12, **which points straight at the minimum**; the unnormalised step −P⁻¹g = (−2,−1) lands on (0,0). That is Newton's step, steepest descent in the Hessian norm (Boyd §9.5, pp. 484-485). It answers the old chapter's puzzle about the dashed line.

**Units (ours).** Re-express the second parameter as v = 10y. Then L = x² + v²/50, gradient at v = 10 is (4, 0.4). A gradient step moves y = v/10 by −0.04η, against −4η before: a hundredfold change from a change of units. Under w = Au the gradient transforms as ∇_u = Aᵀ∇_w, and the induced move in w is −ηAAᵀ∇_w L. Only orthogonal A leaves gradient descent unchanged. This is why preconditioning, per-parameter step sizes and initialisation scale matter.

**Second view (optimisation; ours, standard).** −ηP⁻¹g is the exact minimiser of the model gᵀΔ + (1/2η)ΔᵀPΔ. So a gradient step = "trust the linear model, pay a quadratic price for distance". This predicts what changes when the price changes: the price matrix, not the loss, picks the direction.

**When parameters describe a distribution**, one natural distance is the KL divergence between the model at θ and at θ+Δ; to second order it is ½ΔᵀFΔ with F the Fisher matrix, and steepest descent becomes the *natural gradient* −F⁻¹g (Amari 1998, not opened; [Martens](https://arxiv.org/pdf/1412.1193) §6). It is invariant to smooth invertible reparameterisation only in the small-step limit (Martens §1). One paragraph at most.

### 2.2 How far: the first-order guarantee

If ∇L is Lipschitz with constant M in ℓ2, then L(w+Δ) ≤ L(w) + gᵀΔ + (M/2)‖Δ‖² (the quadratic upper bound; Boyd eq. 9.13 states it under ∇²f ⪯ MI, p. 460). Proof for this generality: integrate d/dt L(w+tΔ) = ∇L(w+tΔ)ᵀΔ and bound ‖∇L(w+tΔ) − g‖ ≤ Mt‖Δ‖. With Δ = −ηg: L(w−ηg) ≤ L(w) − η(1 − Mη/2)‖g‖². So every 0 < η < 2/M decreases the loss when g ≠ 0, and η = 1/M guarantees a drop of ‖g‖²/(2M). For L = x²+2y², M = 4: any η < 1/2 works; the slider's a equals 4η. The bound is sufficient, not necessary (ours: from (2,1) the slider direction still lowers the loss up to a = 8/3, η = 2/3). Conditioning and why one η cannot suit all directions belong to `curvature`.

### 2.3 Rival 1: measure the slopes by finite differences

The first design a student proposes: ∂L/∂w_i ≈ [L(w+he_i) − L(w)]/h. Costs n+1 runs for n parameters (central difference 2n).

**Error (ours, standard; check against Baydin §2.1).** Truncation, by Taylor: forward ≈ (h/2)|L''|, central ≈ (h²/6)|L'''|. Rounding: each computed L carries error about u|L| (u = unit roundoff, 2⁻⁵³ float64, 2⁻²⁴ float32), so the quotient carries about u|L|/h. Balancing: forward best h ∼ √u, best error ∼ √u (half the digits); central h ∼ u^{1/3}, error ∼ u^{2/3}. Constants depend on the size of L and its derivatives. Making h smaller eventually makes the answer *worse*.

[Baydin Figure 3](https://arxiv.org/pdf/1502.05767) (p. 6) shows exactly this for f = 64x(1−x)(1−2x)²(1−8x+8x²)² at 0.2 in double precision.

**Numbers (ours, computed with NumPy, f = eˣ at x = 1, true slope 2.718282; absolute errors).** float64 forward: h=1e−2: 1.4e−2; 1e−5: 1.4e−5; 1e−8: 6.6e−9; 1e−10: 1.5e−6; 1e−12: 4.3e−4. float64 central: 1e−2: 4.5e−5; 1e−5: 3.6e−11; 1e−10: 1.5e−6. float32 estimates: forward h=1e−2 → 2.7319, 1e−4 → 2.7180, 1e−5 → 2.694, 1e−7 → **0** (the two computed values are identical); central 1e−2 → 2.71832, 1e−5 → 2.706. float32 digits depend on the library's `exp`; the finisher should assert only the pattern. For L = x²+2y² the central difference is exact in real arithmetic, because even terms cancel.

Use: finite differences are a good *test* of a gradient (same batch, same random seeds, several h, float64), not a way to train. In one dimension Speelpenning's and Wolfe's complaint: n+1 runs when n is 10⁶ is 10⁶ times too many.

### 2.4 Rival 2: random directions and forward mode

**Forward mode** (Wengert) computes one directional derivative gᵀv exactly (to rounding) alongside the value, by carrying (value, derivative) pairs: dual numbers a + ȧε with ε² = 0, f(a+ȧε) = f(a) + f'(a)ȧε ([Baydin](https://arxiv.org/pdf/1502.05767) §3.1, eq. 5). One pass gives one number; the full gradient needs n passes (v = e_i). Cost per pass is a small constant times the function: Baydin quotes c < 6, typically 2-3 (§3.2, after Griewank-Walther).

Their Table 2 example (p. 10): y = ln x1 + x1x2 − sin x2 at (2,5): y = 11.652, ∂y/∂x1 = 5.5; the reverse pass (Table 3) gives 5.5 and 1.716 together. Good small worked example of the two modes.

**Could one random direction be enough?** [Baydin, Pearlmutter, Syme, Wood and Torr 2022, "Gradients without backpropagation"](https://arxiv.org/pdf/2202.08587): draw v ∼ N(0, I), set ĝ = (gᵀv)v from one forward-mode pass. Then E ĝ = g because E vvᵀ = I (their Theorem 1).

**Variance (ours, elementary; search before implying novelty; [Ren et al.](https://arxiv.org/pdf/2210.03310) Table 1 gives a per-weight-matrix version).** E‖ĝ‖² = E[(gᵀv)²‖v‖²]. Rotate so g = ‖g‖e1: E[v1²(v1² + Σ_{i>1}v_i²)] = 3 + (n−1) = n+2. So E‖ĝ‖² = (n+2)‖g‖² and E‖ĝ−g‖² = (n+1)‖g‖². Put into §2.2: E L(w−ηĝ) ≤ L(w) − η‖g‖² + (M/2)η²(n+2)‖g‖². The best η is 1/(M(n+2)), guaranteeing ‖g‖²/(2M(n+2)). The exact gradient guarantees ‖g‖²/(2M). **So the guaranteed progress per step is n+2 times smaller**: the n probes have not been avoided, only spread over steps. (An upper-bound comparison, not a lower bound on every method.)

**Evidence, both sides.**
- For: Baydin et al. 2022, MNIST. Logistic regression: forward-mode runtime factor 2.435 against reverse 4.389, and it reached backprop's best validation loss in 0.553 of the time (Fig. 3); CNN 0.514 (Fig. 5). Small models, one dataset family.
- Against: [Ren, Kornblith, Liao and Hinton, ICLR 2023](https://arxiv.org/pdf/2210.03310), Table 3 (test error %, supervised): weight-perturbed forward gradient (FG-W) against backprop: MNIST 9.25 vs 2.66; CIFAR-10 55.95 vs 33.62; ImageNet 97.71 vs 36.82. Their fix, perturbing activations and using many local losses (LG-FG-A): CIFAR-10 30.68 (local backprop L-BP 30.75), ImageNet 58.37 vs 36.82. So the variance can be reduced by perturbing fewer quantities, and it still did not reach backprop on the large task. (ImageNet network is their own small MLP-mixer style net; BP numbers are not state of the art.)

Figure: `forward-gradient.webp`.

### 2.5 The cheap gradient principle (second centrepiece)

**Reverse mode.** Run the function, keep intermediate values, then propagate adjoints ū_j = ∂L/∂u_j from the output backwards: ū_j = Σ_{i: j feeds i} ū_i ∂u_i/∂u_j, starting at 1 ([Griewank 2012](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-ismp/52_griewank-andreas-b.pdf) p. 395). One backward pass gives every ∂L/∂w.

**Theorem** (Griewank p. 394 and p. 397; Baydin §3.2): for a program built from a fixed library of elementary differentiable operations,
ops(value and ∇L) ≤ ω · ops(L),
with ω a constant independent of n. Counting multiplications in polynomial programs, ω = 3 exactly (Griewank p. 394); Baur-Strassen's factor 5 counts additions and multiplications (Kakade-Lee Theorem 2.1); Baydin: c < 6, typically 2-3. Say which count each constant refers to.

**Proof idea.** Each elementary operation u_i = φ(its inputs) spawns one reverse operation "add ū_i ∂φ/∂(input) to each input's adjoint", whose cost is at most a constant times the cost of φ, because φ has a bounded number of inputs. Sum over operations. Two operations to show: for a product u = ab: ā += ū b, b̄ += ū a (two multiplications for one).

**Proof for a chain of layers (ours; give this one in full).** h_0 = x, z_l = W_l h_{l−1}, h_l = φ(z_l), W_l of size n_l × n_{l−1}, scalar loss on h_K. Forward multiplications C = Σ n_l n_{l−1}. Backward: δ_K = ∂L/∂z_K; δ_l = φ'(z_l) ⊙ (W_{l+1}ᵀ δ_{l+1}); ∂L/∂W_l = δ_l h_{l−1}ᵀ. The δ recursion costs Σ_{l≥2} n_l n_{l−1} ≤ C, the outer products cost Σ n_l n_{l−1} = C. So value plus all weight gradients ≤ 3C (leading order, ignoring activation costs). Number: widths 784-256-256-10: C = 268,800; δ recursion 68,096; outer products 268,800; total 605,696 ≈ 2.25 C. Finite differences with the 268,800 weights: 268,801 forward runs, ≈ 7.2 × 10¹⁰ multiplications, about 1.2 × 10⁵ times more.

**Why the direction of accumulation matters.** A derivative of a composition is a product of Jacobians J_K⋯J_1. Multiplying from the output end keeps a row vector (vector-matrix products); from the input end with a full basis keeps a matrix with n columns. Forward mode: one column per pass (n passes). Reverse: one row per pass (m passes for m outputs). So reverse wins when m ≪ n, forward when n ≪ m. **There is no cheap Jacobian principle**: cost grows with m in general (Griewank p. 396, example F(x) = b sin(aᵀx)). Hessian-vector products are also cheap (Pearlmutter 1994, via Baydin §4.1); leave to `curvature`.

Finding the *optimal* accumulation order for a general graph is NP-hard (Naumann, via Griewank p. 395).

**Evidence.** [Baydin](https://arxiv.org/pdf/1502.05767) Table 4 / Figure 5 (pp. 15-16), gradient of a Helmholtz free-energy function, time relative to the function at the same n: at n = 50 reverse AD 1.96, forward AD 7.69, central differences 28.63; at n = 8: 2.16, 2.66, 6.93. Reverse stays flat near 2; the others grow. These are wall-clock times of one library (DiffSharp 0.5.7); the growing curves are well below the raw operation counts (n or 2n), so use them for the trend only. Baydin et al. 2022 §2.3 quotes typical reverse-mode runtime factors of 5-10 in practice (Hascoët 2014), and measured 2.2-4.4 on their MNIST models.

Figure: `gradient-cost.webp`.

### 2.6 The price: memory

The backward pass needs forward values (h_{l−1}, φ'(z_l)) in reverse order. Griewank p. 397: memory of plain reverse mode grows like the operation count of the function. For the layer chain: activations for every layer and every example.

**Checkpointing** (foreshadowed by Bennett 1973, per Griewank p. 389; `checkpointing` owns detail). [Chen et al. 2016](https://arxiv.org/pdf/1604.06174): cut an n-layer chain into k segments, store only segment boundaries, recompute each segment during backward. Peak memory ≈ O(n/k) + O(k) (their eq. 1; here n is the number of layers), minimised at k = √n, giving O(√n) for one extra forward pass. Applying it recursively gives O(log n) memory for O(n log n) forward work (§4.4). Reported: feature memory of a 1,000-layer ResNet on ImageNet from 48 GB to 7 GB (abstract), at roughly 30% extra running time in their measurements (§5). Griewank p. 397 gives a logarithmic trade-off in general programs.

**Reversible layers** remove most storage instead: [Gomez et al. 2017](https://arxiv.org/pdf/1707.04585) (RevNet) reconstructs each block's input from its output; activation storage independent of depth; about 4N operations against 3N for ordinary backprop (≈ 33% more; 5N in their TensorFlow implementation). Accuracy: CIFAR-10 error ResNet-110 5.74% vs RevNet-110 5.76%; ImageNet top-1 error ResNet-101 23.01% vs RevNet-104 23.10% (Tables 3-4). Cost: architecture constrained, and reconstruction carries rounding error. One or two sentences.

Figure: `checkpoint-memory.webp`.

### 2.7 Points with no derivative

ReLU(x) = max(x,0) has no derivative at 0: one-sided slopes 0 and 1. A locally Lipschitz function is differentiable almost everywhere (Rademacher). The **Clarke subdifferential** ∂f(x) is the convex hull of limits of nearby gradients (Kakade-Lee eq. 1); it is {∇f} where f is C¹, and the convex subdifferential for convex f. For ReLU at 0 it is [0,1]; for |x| it is [−1,1].

**What PyTorch does** ([autograd notes, "Gradients for non-differentiable functions"](https://docs.pytorch.org/docs/stable/notes/autograd.html), read December 2026), rules in order: (1) use the gradient if differentiable; (2) convex locally: the minimum-norm subgradient; (3) concave: minimum-norm supergradient; (4) else, if defined, define by continuity (so `sqrt` at 0 gives `inf`), choosing arbitrarily among several; (5) outside the domain: arbitrary, often NaN. Consequences (from the rules): |x| at 0 → 0; ReLU at 0 → 0; max(x, y) at x = y → (½, ½), but max(x, c) with a fixed scalar c at x = c → 0.

**The catch: the chain rule fails at kinks** (Kakade-Lee §1). f1(x) = x, f2(x) = ReLU(x) − ReLU(−x), f3 = 10f1 − 9f2 are the same function x. With ReLU'(0) = 0, AD returns at 0: f1' = 1, f2' = 0, f3' = 10. All true derivatives are 1. No single choice of ReLU'(0) fixes every program (their footnote: ½ repairs these but not another composition). A derivative computed by AD is a property of the *program*, not only of the function.

**Why training still works.** For ReLU-type networks, for almost every initial parameter vector and any choice s of ReLU'(0) in a bounded range, backprop returns the true gradient; the bad set lies in finitely many lower-dimensional manifolds (Bolte-Pauwels; restated as Theorem 1 of [Bertoin et al.](https://arxiv.org/pdf/2106.12915), appended original paper). Bolte and Pauwels define *conservative fields*, set-valued derivatives that obey the chain rule, show AD outputs are such fields, that they equal the gradient almost everywhere, and prove convergence in values for the non-smooth SGD used in practice (their assumptions: semialgebraic or definable functions). Kakade and Lee give a randomised AD that returns a true Clarke subgradient almost surely at ≤ 6× the function cost under a constraint-qualification assumption on the program (their Theorem 3.1).

**Evidence, with a correction you must respect.** "Almost every" is about real numbers; machines use finitely many. Bertoin, Bolte, Gerchinovitz and Pauwels (NeurIPS 2021) reported large effects of ReLU'(0) on training. **Their 2023 erratum** ([arXiv v4](https://arxiv.org/pdf/2106.12915), first pages) says the experiments had an implementation bug. Corrected: the choice does change some runs at low precision (their sampled initialisations hit the difference set in 100% of cases at 16 bits, 43% at 32, 0% at 64; impacted mini-batches 0.005%, 0.0002%, 0: Table 1), but for reasonable values (0 to 1) there is **no observable effect** on training loss or test accuracy; visible damage needs absurd values, roughly 1,000 and above. Never quote the original figures.

### 2.8 An exact gradient can still be useless: vanishing and exploding

Recurrence or deep chain x_t = F(x_{t−1}, θ). The sensitivity of a late loss to an early state is a product of t−k Jacobians: ∂x_t/∂x_k = ∏_{i=k+1}^{t} ∂x_i/∂x_{i−1} ([Pascanu et al.](https://arxiv.org/pdf/1211.5063) eq. 5). For x_t = Wσ(x_{t−1}) + …, each factor is W diag σ'(x_{i−1}).

**Bound (their §2.1, stated correctly).** Let |σ'| ≤ γ and s = largest **singular value** of W. Then ‖∂x_t/∂x_k‖ ≤ (sγ)^{t−k}. So sγ < 1 is *sufficient* for vanishing; sγ > 1 is *necessary* for explosion, not sufficient. γ = 1 for tanh, ¼ for the logistic sigmoid. **Caution:** the paper words this with the "largest eigenvalue" of W; its own proof bounds a 2-norm, which is the largest singular value, and for non-normal W the two differ (ours: W = [[0.5, 10],[0, 0.5]] has spectral radius 0.5, yet (W⁵)₁₂ = 5·0.5⁴·10 = 3.125). The eigenvalue version is right for the long-time behaviour of a linear recurrence with fixed W.

**Scalar example (ours).** 0.9⁵⁰ ≈ 0.0052; 1.1⁵⁰ ≈ 117.

**The wall.** Their one-unit example x_t = wσ(x_{t−1}) + b, loss (σ(x_50) − 0.7)², x_0 = 0.5, has a near-vertical cliff in the (w,b) error surface (Fig. 6). A gradient step taken on the cliff face jumps far away. **Clipping** (Algorithm 1): if ‖g‖ ≥ threshold, g ← (threshold/‖g‖) g. It keeps the direction and bounds the length, so it remains a descent direction on the same batch. (In Theorem 1's terms: a trust region on the step.) Proposed after Mikolov's elementwise clipping; they suggest setting the threshold from statistics of the gradient norm. It does nothing for vanishing gradients, for which they add a regulariser; `lstm`, `residual`, `initialisation` own the structural fixes.

**Evidence.** Pascanu et al.: temporal-order task, SGD with clipping plus regulariser solved sequences up to 200 steps with 100% success (Fig. 7 compares success rate of SGD, SGD-C, SGD-CR against length). Table 1 (negative log-likelihood per step, test), SGD → SGD+clipping: Piano-midi 7.56 → 7.53, Nottingham 3.80 → 3.48, MuseData 7.11 → 6.99; Table 2, Penn Treebank characters 1.50 → 1.42 bits. Training error improved too, so clipping fixes optimisation and is not acting as a regulariser (their reading).

Depth version: [Glorot and Bengio 2010](https://proceedings.mlr.press/v9/glorot10a/glorot10a.pdf), §4.2.2: average singular value of layer Jacobians ≈ 0.8 with their normalised initialisation against 0.5 with the then-standard one (tanh networks). `initialisation` owns it.

## 3. Variants (table material)

| Way to get derivative information | Cost for all n slopes | Accuracy | Memory beyond the function | Use |
| --- | --- | --- | --- | --- |
| Symbolic expression | can grow exponentially ("expression swell", Baydin §2.2, Table 1) | exact | expression size | closed forms |
| Finite differences | n+1 or 2n runs | half or two thirds of the digits | none | testing |
| Forward mode | n passes, each c×run | to rounding | about the same as a run | few inputs; one direction |
| Random forward gradient | 1 pass, noisy (variance ∝ n) | unbiased | small | research; limited scale |
| Reverse mode | 1 backward pass, ω×run | to rounding | grows with operations | training |
| Reverse + checkpoints | more recomputation | to rounding (same ops) | e.g. O(√layers) | large models |

Also symbolic vs AD: AD applies the rules to *numbers* step by step and shares intermediate values; it handles loops and branches by differentiating the path actually taken (Baydin §3).

## 4. Limits and open questions

- First order, local: no certificate of a minimum, nothing about finite steps without a curvature or Lipschitz bound.
- Direction depends on parameterisation; no norm is given by the problem. Which metric suits neural networks is still debated.
- Requires a differentiable path. Discrete choices (sampling, argmax, quantisation) need other estimators (`policy-gradients`, `quantisation`).
- Training uses a gradient from a sample of the data: a different question (`sgd`).
- Cheap in arithmetic, not in memory or data movement.
- At kinks AD is program-dependent; theory is almost-everywhere and in real arithmetic.
- Exactness is not usefulness: cliffs and vanishing products.

## 5. Evidence summary (each number tests a claim)

| Claim | Evidence |
| --- | --- |
| Shrinking h past a point hurts | Baydin Fig. 3; float32 numbers §2.3 |
| Reverse cost is flat in n | Baydin Table 4; layer count §2.5 |
| Probing is slow at scale | n+2 bound; Ren Table 3 (and Baydin 2022 counter-case on small MNIST) |
| Memory can be traded for time | Chen Fig. 5; Gomez Tables 3-4 |
| Kink conventions rarely matter | Bertoin erratum Table 1, Fig. 3 |
| Exploding gradients are an optimisation failure that clipping helps | Pascanu Tables 1-2 |

## 6. Check-yourself ideas (with answers)

- Parameters are rescaled, w' = 10w. How does one gradient step, mapped back to w, change? (100× smaller.)
- Steepest descent under ℓ∞ with g = (4, −0.001)? (Move (−1, +1): the tiny slope gets a full step; drop 4.001.) Under ℓ1? (Only coordinate 1.)
- A function takes n inputs and m = n outputs: does reverse mode beat forward mode for the full Jacobian? (No general advantage.)
- A forward-difference check disagrees with autograd at h = 1e−8 in float32. Bug? (Not evidence: the difference is below rounding.)
- ReLU(x) − ReLU(−x) at x = 0 in PyTorch: what gradient, and what is the derivative? (0; 1.)
- With random forward gradients and n = 10⁶, by what factor must the guaranteed step shrink? (n+2.)
- Gradient norm clipping at threshold c: what is the longest SGD step? (ηc.)

## 7. Figures

All in `public/figures/gradients/`, cropped from the sources and viewed once. Licences: not checked; record URL and "licence unchecked" in `book/reviews/gradients.md`.

1. `finite-difference.webp`: log-log plot of derivative error against h, forward (solid) and central (dashed), with rounding and truncation regimes. Caption: "Error of two finite-difference estimates in double precision. Shrinking h removes truncation error until rounding takes over. Baydin, Pearlmutter, Radul and Siskind, [Automatic differentiation in machine learning: a survey](https://arxiv.org/pdf/1502.05767), fig. 3, p. 6."
2. `steepest-norms.webp`: two panels, the same −∇f with an ellipse ball (left) and a diamond (right); the steepest direction is where a level line last touches the ball. Panels joined side by side by us. Caption: "The same gradient, two meanings of unit length, two steepest directions. Boyd and Vandenberghe, [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), figs. 9.9 and 9.10, pp. 477-478." Their Δx_nsd is our v*.
3. `gradient-cost.webp`: time against n (top linear, bottom log) for f, numerical, forward AD and reverse AD. Caption: "Reverse mode stays a constant multiple of the function while the other methods pull away. Baydin et al., [survey](https://arxiv.org/pdf/1502.05767), fig. 5, p. 16; one implementation, one test function." Times are relative to f at n = 1, so f itself rises; compare the gaps on the log panel.
4. `forward-gradient.webp`: five random directions (orange), the resulting forward gradients (blue), their mean (green) and the true gradient (red) on the Beale function. Caption: "Single-probe estimates scatter widely around the gradient. Baydin, Pearlmutter, Syme, Wood and Torr, [Gradients without backpropagation](https://arxiv.org/pdf/2202.08587), fig. 1, p. 3." In the paper the drawn arrows and contours live in two dimensions; the scatter worsens as n grows.
5. `checkpoint-memory.webp`: two panels stacked by us, memory against ResNet depth, log-log. The top compares allocation strategies, the bottom measured GPU memory. Caption: "Recomputing inside segments bends the memory curve from linear to sublinear in depth. Chen, Xu, Zhang and Guestrin, [Training deep nets with sublinear memory cost](https://arxiv.org/pdf/1604.06174), fig. 5, p. 9, panels stacked."
6. `cliff.webp`: error surface over (w, b) with a sheer wall; solid path jumps away, dashed path (clipped) stays. Caption: "A step taken on a cliff face overshoots; rescaling the gradient keeps the iterate nearby (dashed). Pascanu, Mikolov and Bengio, [On the difficulty of training recurrent neural networks](https://arxiv.org/pdf/1211.5063), fig. 6, p. 5 of the PDF; a schematic overlay of trajectories on a one-unit network's error."

Priority if fewer: 2, 1, 3, 6; then 5, 4. Keep `<Contours />` in addition.

## 8. Source ids for `book/sources.json`

Existing: `direction`, `calculus`. Check the file for others before adding. PDFs under `library/papers/<folder>/paper.pdf`: baydin-ad, griewank-who, lemarechal-cauchy, robbins-monro, rhw86, speelpenning80, boyd-cvx, martens-ng, schmidhuber15, kakade-lee, bolte-pauwels, bertoin-relu0, torch-autograd (`notes.md`), forward-grad, ren-localfg, chen-sublinear, gomez-revnet, pascanu13, glorot10. (`hochreiter91` downloaded, unread.)

## 9. Not opened or not verified

- Originals not opened: Leibniz 1676, L'Hôpital, Cauchy 1847 (quoted via Lemaréchal), Wengert 1964, Linnainmaa 1970/1976, Ostrowski 1971, Werbos 1974/1981, Parker 1985, LeCun 1985, Kelley/Bryson/Dreyfus, Baur-Strassen 1983, Morgenstern 1985, Griewank-Walther's book, Amari 1998, Bengio et al. 1994, Hochreiter 1991.
- Speelpenning: only pp. 1-4. Bolte-Pauwels: abstract and introduction; theorems not checked line by line. Kakade-Lee: main text, not the appendix proofs. Gomez and Glorot: cited passages only.
- Chen: 48 → 7 GB from the abstract, 30% from the experiments section; other values read off a log plot are approximate.
- "Ours" derivations (uniform-remainder proof, ℓ∞/ℓp rows, units example, layer count, variance and rate bound, float32 numbers, non-normal matrix) need the finisher's script.
