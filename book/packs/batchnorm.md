# Source pack: `batchnorm` (Batch normalisation), with satellite `layernorm`

Collected 2026-12-29. "Ours" marks a derivation or computation made for this pack. None is claimed as new mathematics. Every "ours" number and identity is reproduced by `book/packs/batchnorm-check.py` (CPU, float64). Page numbers are PDF pages. Saved PDFs are `library/papers/<id>/paper.pdf`, extracted text `library/text/<id>.txt`.

Symbols follow `book/notation.md`: rows are examples or tokens, the last axis holds features, `B` is the physical batch, `N` tokens, `d` width. Here `m` is the number of entries that share one statistic.

## 0. Assignment

- `src/graph.ts:108`: `batchnorm`, tier 2, **standard**, needs `mlp`, `variance`, `backprop`. Question "How can a layer keep its activation scale manageable during training?" Answer "Batch norm standardises each feature using batch statistics, then learns a scale and offset." Connection from `grpo` (graph.ts:1342).
- `src/graph.ts:109`: `layernorm`, tier 2, **full**. Question "How can each token control its own feature scale without batch statistics?" `block` needs it, `rmsnorm` needs it.
- No `batchnorm.mdx` or `layernorm.mdx` exists, and `book/exercises/batchnorm.yaml` has no card for either. Nothing has to survive except the two ids and graph strings.
- The spine anchors one survey at `batchnorm` covering `layernorm`. The graph gives `layernorm` its own `full` page. Section 13 is written to stand alone as that page; the shared theory (sections 3 and 4) should be linked, not repeated.
- Owned elsewhere: signal scale at step zero, residual downscaling and Yang et al.'s gradient explosion (`initialisation`); pre-LN versus post-LN, RMSNorm (`block`); Adam, decoupled decay, warmup (`adam`); shuffled and synchronised batch statistics in contrastive training (`moco`, `simclr`, `data-parallel`).

### The entry, corrected

**Essence.** Normalisation divides activations by a statistic of those activations, so (with no epsilon) the loss does not change when the weights feeding that normaliser are rescaled. Their length then changes only how far a gradient step turns them. Batch and layer normalisation differ in which entries share the statistic, and so in whether examples influence each other.

**Question** (kept). The student can choose a good scale at step zero, but cannot say what happens when the scale is reset at every step, or why that helps.

**Main result** (kept, conditions added). Let `L(aw) = L(w)` for all `a > 0`, with `L` differentiable at `w ≠ 0`. Then `wᵀ∇L(w) = 0` and `∇L(aw) = ∇L(w)/a`. A plain gradient step gives `‖w'‖² = ‖w‖² + η²‖∇L(w)‖²`, and the direction `u = w/‖w‖` moves exactly as a step of size `η/‖w‖²` from `u` followed by projection onto the sphere.

Corrections to the entry:

1. **Exactness needs `ε = 0`** and every path from `w` to the loss must pass through the normaliser. With `ε > 0` the identity fails by an exact, computable amount (section 3).
2. **"Hidden step size" is a statement about plain SGD.** Momentum changes the formulas, Adam changes the exponent (section 5).
3. **Layer norm invariance is per weight matrix**, not per neuron. In a pre-LN transformer no single matrix is invariant, but the set of all writers to the residual stream is (section 13, ours).
4. **"14 times fewer steps" is not batch norm alone.** It is the BN-x5 recipe: five times the learning rate, no dropout, less L2, faster decay. Batch norm alone took 13.3 against 31.0 million steps, a factor of 2.3 ([Ioffe and Szegedy](https://arxiv.org/pdf/1502.03167), Sec. 4.2 and Fig. 3, pp. 6-7).
5. Santurkar's Theorem 4.1 also assumes the two networks' gradients are taken at the same point (section 7).
6. Entry's simulation (7.03 against 7.07) reproduces: ours gives 7.070 against 7.071.

## 1. Introduction and history

Start from what the student can do: pick initial weights so that signal variance is preserved (`initialisation`). That holds at step zero only. After updates, the scale of every hidden feature depends on all earlier weights. The naive fix is to standardise activations; section 2 shows why doing so outside the gradient fails.

Dated history:

- **Input standardisation.** Normalised, decorrelated inputs speed convergence (LeCun et al. 1998b, as cited by [Ioffe and Szegedy](https://arxiv.org/pdf/1502.03167) p. 2; not opened for this claim).
- **Before 2015.** Ioffe and Szegedy (p. 2-3) cite attempts to whiten activations or to normalise with single-example statistics (Lyu and Simoncelli 2008). Do not write that batch norm was the first activation normalisation: AlexNet's local response normalisation preceded it ([Wu and He](https://arxiv.org/pdf/1803.08494) p. 2).
- **February 2015.** [Ioffe and Szegedy](https://arxiv.org/pdf/1502.03167): batch normalisation, motivated by "internal covariate shift", their name for the change in the distribution of activations caused by parameter updates (p. 2). Published at ICML 2015 (venue from memory, not checked).
- **February 2016.** [Salimans and Kingma](https://arxiv.org/pdf/1602.07868): weight normalisation, `w = g v/‖v‖`, no batch dependence (p. 2).
- **July 2016.** [Ba, Kiros and Hinton](https://arxiv.org/pdf/1607.06450): layer normalisation, motivated by recurrent networks and small batches (pp. 1-2). [Ulyanov et al.](https://arxiv.org/pdf/1607.08022): instance normalisation.
- **February 2017.** [Ioffe](https://arxiv.org/pdf/1702.03275): batch renormalisation for small or non-i.i.d. batches.
- **June 2017.** [van Laarhoven](https://arxiv.org/pdf/1706.05350): under normalisation, L2 decay controls the effective learning rate.
- **2018.** [Hoffer et al.](https://arxiv.org/pdf/1803.01814) (decay and step size), [Wu and He](https://arxiv.org/pdf/1803.08494) (group norm), [Santurkar et al.](https://arxiv.org/pdf/1805.11604) (test of the covariate shift explanation), [Bjorck et al.](https://arxiv.org/pdf/1806.02375), [Arora, Li and Lyu](https://arxiv.org/pdf/1812.03981) (convergence theorem).
- **2019-2021.** [Li and Arora](https://arxiv.org/pdf/1910.07454), [Li, Lyu and Arora](https://arxiv.org/pdf/2010.02916), [Wan et al.](https://arxiv.org/pdf/2006.08419) (equilibrium dynamics), [De and Smith](https://arxiv.org/pdf/2002.10444), [Brock et al.](https://arxiv.org/pdf/2102.06171) (networks without normalisation), [Wu and Johnson](https://arxiv.org/pdf/2105.07576) (pitfalls of the batch).

**Core statement (candidate blockquote).** > **The normalisation idea.** Divide a layer's activations by their own spread, and differentiate through that division; the loss then ignores the length of the weights before it, and their length only sets how fast their direction turns.

Questions the chapter answers: what the transform is and why it must sit inside the gradient; what its backward pass removes; what happens to weight length and step size; why decay still matters; why it helps (disputed); what depending on the batch costs; what changes when the axis changes.

## 2. The batch normalising transform

For one feature with values `x_1..x_m` over a mini-batch ([Ioffe and Szegedy](https://arxiv.org/pdf/1502.03167), Algorithm 1, p. 3):

```
μ  = (1/m) Σ x_i
σ² = (1/m) Σ (x_i − μ)²          (biased, divisor m)
x̂_i = (x_i − μ) / sqrt(σ² + ε)
y_i = γ x̂_i + β                   (γ, β learned, one pair per feature)
```

- `γ = sqrt(σ² + ε)`, `β = μ` recovers `y = x`, so the layer can represent the identity (p. 3). State this as the reason for `γ, β`.
- Ioffe and Szegedy make two simplifications from full whitening (pp. 3-4): each feature separately (no covariance inverse, which would be singular for small batches), and mini-batch statistics so that gradients can flow through them.
- They insert it before the nonlinearity, `z = g(BN(W u))`, and drop the bias, which mean subtraction cancels (p. 5).
- Convolutions: one mean, variance, `γ`, `β` per channel, pooled over batch and positions, so `m = B·H·W` (p. 5; [Murphy](https://github.com/probml/pml-book) `pml-book` p. 507).

**Worked example (ours).** `x = (2, 4, 6, 8)`, `ε = 0`: `μ = 5`, `σ² = 5`, `x̂ = (−1.342, −0.447, 0.447, 1.342)`. With `γ = 2`, `β = 1`: `y = (−1.683, 0.106, 1.894, 3.683)`.

**The natural first design, and why it fails** (paper p. 2). Add a learned bias `b` to `u`, then subtract the mean, `x̂ = u + b − E[u + b]`, but compute the gradient treating `E` as a constant. The step `Δb ∝ −∂ℓ/∂x̂` changes nothing, since `u + b + Δb − E[u + b + Δb] = u + b − E[u + b]`. So `b` grows without bound while the loss stays fixed. The authors report that the model "blows up" when normalisation parameters are computed outside the gradient step.

**At inference** ([paper](https://arxiv.org/pdf/1502.03167) p. 4, Algorithm 2): replace batch statistics by population estimates, `E[x] = E_B[μ_B]`, `Var[x] = m/(m−1) · E_B[σ_B²]`. The layer is then affine in each feature and can be folded into the preceding linear map: `W' = γ ⊙ W/σ`, `b' = γ ⊙ (b − μ)/σ + β` (`pml-book` p. 507).

**Library behaviour** (PyTorch 2.15 source, `torch/nn/modules/batchnorm.py`, read locally; docs <https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html> not fetched): `eps=1e-5` under the square root; running statistics are exponential averages `new = 0.9·old + 0.1·batch` (its `momentum=0.1`); training normalises with the biased variance but stores the unbiased one; `model.eval()` switches to the stored statistics. A training batch with one value per channel raises an error (`functional.py`). `BatchNorm1d` on 3-D input expects `(B, channels, length)`, so a `B×N×d` table must be transposed.

## 3. The backward pass

One statement covers batch and layer normalisation; only the index set differs. Let `N_ε(x) = (x − μ1)/s` with `s = sqrt(σ² + ε)`, `x ∈ R^m`.

**Proposition (Jacobian).** `J = ∂x̂/∂x = (1/s)(I − 11ᵀ/m − x̂x̂ᵀ/m)`.

*Proof (ours).* `∂μ/∂x_j = 1/m`. `∂s²/∂x_j = (2/m)(x_j − μ)` (the term from `μ` cancels because deviations sum to zero), so `∂s/∂x_j = x̂_j/m`. Then `∂x̂_i/∂x_j = (δ_ij − 1/m)/s − (x_i − μ)/s² · x̂_j/m`. ∎

**Consequences (ours).** `J` is symmetric. `J1 = 0`. Since `‖x̂‖² = mσ²/s²`, `J x̂ = (ε/s³) x̂`. Every vector orthogonal to `1` and `x̂` has eigenvalue `1/s`. So:

- `ε = 0`: `J = P/σ`, with `P` the orthogonal projector of rank `m − 2`. Backpropagation removes the components of the incoming gradient along `1` and along `x̂`, then divides by `σ`.
- `ε > 0`: the `1` component is still removed exactly; the `x̂` component is not removed but multiplied by `ε/s³` instead of `1/s`, a factor `ε/(σ² + ε)` smaller.
- `m = 2`, `ε = 0`: rank zero. The output is always `±1` and no gradient passes. `m = 1`: the output is identically `β`.

The full backward pass, with `g = ∂L/∂y`:

```
∂L/∂β = Σ g_i        ∂L/∂γ = Σ g_i x̂_i
∂L/∂x = γ J g = (γ/s) (g − mean(g)·1 − x̂ · mean(g ⊙ x̂))
```

This equals the chain rule through `μ_B` and `σ_B²` printed in the paper (p. 4). The point to teach: each `∂L/∂x_i` contains `g_j` of every other example.

**Worked example (ours, continues section 2).** `g = (1, 0, 0, 0)`: `∂L/∂x = (0.268, −0.358, −0.089, 0.179)`. It sums to zero, although only example 1 had an upstream gradient: examples 2 to 4 receive gradient because they set the statistics. With `ε = 1` (exaggerated on purpose): `(0.306, −0.306, −0.102, 0.102)`, eigenvalues of `J` are `0, 0.068, 0.408, 0.408`.

## 4. Scale invariance and the effective step size

**Setting.** A unit computes `z = Hw` over the batch (`H ∈ R^{B×d}`, rows `h_i`), then `y = γ N_ε(z) + β`, then the loss. A bias added to `z` is cancelled and has zero gradient.

**Gradient (ours).** `∇_w L = Hᵀ J (γ g)`.

**Theorem (scale invariance).** Suppose `ε = 0`, `z` is not constant on the batch, `L` is differentiable, and `w` reaches the loss only through this normaliser. Then for `a > 0`: `L(aw) = L(w)`, `∇L(aw) = ∇L(w)/a`, `wᵀ∇L(w) = 0`, and the Hessian satisfies `∇²L(aw) = ∇²L(w)/a²`.

*Proof.* `N_0(a z) = N_0(z)` gives invariance. Differentiate `L(aw) = L(w)` in `w`: `a∇L(aw) = ∇L(w)`; differentiate again for the Hessian. Differentiate in `a` at `a = 1`: `wᵀ∇L(w) = 0`. ∎ (Statements: [Arora et al.](https://arxiv.org/pdf/1812.03981) Lemmas 2.2 and 2.4, pp. 4, 6; [van Laarhoven](https://arxiv.org/pdf/1706.05350) p. 3; [Ioffe and Szegedy](https://arxiv.org/pdf/1502.03167) p. 5 already noted `BN((aW)u) = BN(Wu)` and that larger weights get smaller gradients.)

**With ε > 0 (ours, exact).** `wᵀ∇_w L = ε/(σ² + ε) · Σ_i (∂L/∂x̂_i) x̂_i`. *Proof:* `wᵀHᵀJ g̃ = zᵀJ g̃` with `g̃ = γg`; `z = s x̂ + μ1`; `J1 = 0` and `J x̂ = (ε/s³)x̂`. ∎ So the default `ε = 1e-5` is harmless while `σ² ≫ 1e-5`, and it is not harmless for a feature with tiny spread. Arora et al. (p. 5) note the same break and, for their theorem only, replace `ε` by `ε‖w‖²`.

**Which parameters are invariant.** Weights (or convolution filters) feeding a normaliser. Not `γ`, `β`, not the final classifier, not a weight that also feeds a skip path or is tied elsewhere. With ReLU networks fully batch-normalised, the `(γ, β)` of an interior layer are jointly invariant too (Arora et al. p. 4).

**Theorem (one gradient step).** Put `r = ‖w‖`, `u = w/r`, `ĝ = ∇L(u)`. For `w' = w − η∇L(w)`:

```
r'² = r² + η²‖ĝ‖²/r²                                     (1)
u'  = normalise( u − (η/r²) ĝ )                          (2)
```

*Proof.* `∇L(w) = ĝ/r`, orthogonal to `w`: Pythagoras gives (1). `w − ηĝ/r = r (u − (η/r²) ĝ)`, and normalising removes the factor `r`, giving (2). ∎ (Arora et al. Theorem 2.5, p. 6.) So `η_eff = η/r²` is the step size of the direction, and it can only fall without decay. The direction is all that the function depends on.

**Consequence (ours).** If `‖ĝ‖ = G` stays constant, then `r_{t+1}⁴ ≥ r_t⁴ + 2η²G²`, so `r_t⁴ ≥ r_0⁴ + 2η²G²t` and `η_eff ≤ η/sqrt(r_0⁴ + 2η²G²t)`: a schedule of order `1/sqrt(t)` without anyone asking for it.

**What has been proved from this** ([Arora, Li and Lyu](https://arxiv.org/pdf/1812.03981) pp. 2-7). For smooth networks: full-batch gradient descent reaches a stationary point at rate `O(T^{-1/2})` for **any** fixed step size on the invariant weights, provided the step for the other parameters is set from their smoothness (Theorem 3.1); SGD reaches `O(T^{-1/4} polylog T)` under bounded noise, with the schedules of Theorem 4.2 (p. 8; not checked line by line). **Limits:** ReLU is excluded, `ε` is modified, stationary is not minimum, and nothing is said about test error. Their experiments (p. 3 summary) still needed a tuned rate for the best test accuracy.

**The initial scale is part of the step size.** Multiplying the initial invariant weights by `C` is the same as dividing their step size by `C²` (Arora et al. p. 6).

## 5. Weight decay under normalisation

L2 decay cannot restrict the function computed by an invariant weight: any function is available at any norm ([van Laarhoven](https://arxiv.org/pdf/1706.05350) pp. 1-2). It changes `r`, hence `η_eff` (p. 3). Without it `r` grows and `η_eff` shrinks.

Use the update `w' = (1 − ηλ)w − η∇L(w)` (for plain SGD, coupled and decoupled decay agree). van Laarhoven writes the penalty as `λ‖w‖²` without the half, so check factors of two when quoting.

**Exact recursion (ours; Wan et al. eq. 15 give the approximation).**

```
r'² = (1 − ηλ)² r² + η² G_t² / r²,      G_t = ‖∇L(u_t)‖
```

**Proposition (equilibrium, constant G).** For `0 < ηλ < 1` the fixed point is

```
r*⁴ = η G² / (λ (2 − ηλ)) ,      r*² ≈ G sqrt(η/(2λ))
η_eff* = η/r*² = sqrt(ηλ(2 − ηλ)) / G ≈ sqrt(2ηλ)/G
cos(angle between u and u') = 1 − ηλ,  so the angle ≈ sqrt(2ηλ)
```

*Proof (ours).* Set `r' = r`. For the angle, `u·u' = w·w'/(r r') = (1 − ηλ) r/r'`, since `w·∇L = 0`. The map `f(q) = (1−ηλ)² q + η²G²/q` on `q = r²` has `f'(q*) = 2(1−ηλ)² − 1 ≈ 1 − 4ηλ`, so the approach is geometric with time constant about `1/(4ηλ)` steps. ∎

The surprise to teach: **the angle turned per step does not depend on the gradient size at all.** It is fixed by `ηλ`.

**Numbers (ours).** `η = 0.1`, `λ = 0.001`, `G = 1`: `r*² = 7.071`, angle `0.01414` rad, time constant 2,500 steps. With random tangent gradients with `E‖ĝ‖² = 1`, `d = 50`, averaged over 200,000 steps after burn-in: `r² = 7.070`, angle `0.01407`.

**Momentum** ([Wan et al.](https://arxiv.org/pdf/2006.08419) Theorems 1-3, pp. 5-6): under `ηλ ≪ 1`, `sqrt(ηλ) < (1−α)²` and stationary second moments of the unit gradient (adjusted by the momentum cross term), `r*⁴ = Lη / (λ(1−α)(2 − λη/(1+α)))` and the angle tends to `sqrt(2ηλ/(1+α))`, with `α` the momentum and `L` the mean adjusted squared unit gradient. Our simulation at `α = 0.9`: `r² = 22.34` against 22.36, angle 10.21 against 10.26 mrad. Their conditions are sufficient ones, not a claim about every network.

**Measured** (Wan et al. Fig. 2, p. 7; figure `norm-equilibrium.webp`): ResNet-50, ImageNet, `η = 0.2`, `λ = 1e-4`, one convolution. Observed angle matches `sqrt(2ηλ) ≈ 0.0063` for SGD and `≈ 0.0046` with momentum 0.9. Note that the unit gradient norm was still rising slowly (panel a, not in our crop), so the norm tracks a moving equilibrium.

**Decay as an exponential learning rate** ([Li and Arora](https://arxiv.org/pdf/1910.07454) Theorem 1.1, p. 2). For an invariant loss and no momentum, SGD with decay `λ` visits the same directions as SGD without decay with step `η_t = (1 − ηλ)^{-2t-1} η`. *Proof (ours):* write `w_t = c^t v_t` with `c = 1 − ηλ`; then `v_{t+1} = c^{-(t+1)}[c^{t+1}v_t − η c^{-t}∇L(v_t)] = v_t − η c^{-2t-1}∇L(v_t)`. ∎ The theorem with momentum replaces `c` by a root of `x² − (1 + α − ηλ)x + α = 0`.

**Other optimisers** ([van Laarhoven](https://arxiv.org/pdf/1706.05350) Table 1 and pp. 4-5, heuristic scalings): RMSProp and Adam divide by the gradient's size, so `η_eff ∝ η/r`, not `η/r²`; Adam steps are not orthogonal to `w`, so (1) fails. Link `adam`.

**Limits of the equilibrium picture.**

- `G` depends on the direction, the data and the schedule. [Li, Lyu and Arora](https://arxiv.org/pdf/2010.02916) (pp. 2-6) model training by a stochastic differential equation whose "intrinsic learning rate" is `ηλ`, and **conjecture** (not prove) that the time to equilibrium in function space scales as `1/(ηλ)`. Their SDE treats SGD as Gaussian-noise diffusion, itself an approximation.
- In full-batch training that nearly interpolates, `G → 0`, decay shrinks `w`, and the loss is non-smooth at the origin: they observe repeated jumps between low and high loss (pp. 4-5, PreResNet32 on 1,000 CIFAR images). [Li and Arora](https://arxiv.org/pdf/1910.07454) Theorem 3.1 (p. 8) gives a toy problem where either decay or normalisation alone reaches zero training error and both together do not.
- Later test in non-stationary tasks: [Lyle et al. 2024](https://arxiv.org/pdf/2407.01800) (preprint, pp. 1-5) find that with layer norm, norm growth lowers the effective rate enough to hurt continual learning, and that in some deep RL agents this implicit decay was needed. Their remedy projects weights to fixed norm.
- [Zhang et al.](https://arxiv.org/pdf/1810.12281) (p. 5, CIFAR-100) find most of decay's generalisation gain comes from the normalised layers, through the effective rate; other mechanisms act where there is no normalisation or with K-FAC.

## 6. The covariate shift hypothesis

**The inventors' claim.** Changes in input distributions slow training, and fixing means and variances removes this ([paper](https://arxiv.org/pdf/1502.03167) pp. 1-2). Their evidence is indirect: on a 3-layer sigmoid MNIST network the percentiles of one activation's input are steadier with BN (Fig. 1, p. 6, `mnist-percentiles.webp`). A stable distribution and faster training appear together; no experiment there separates them.

Also note the logic gap: fixing each feature's mean and variance does not fix its distribution, the joint distribution, or the labels' relation to it.

**The test** ([Santurkar et al.](https://arxiv.org/pdf/1805.11604) Sec. 2, p. 3; details p. 12, Sec. A.2.1). VGG on CIFAR-10. After each BN layer they add i.i.d. noise per example whose mean and variance are redrawn at every step (`n_μ = 0.5`, `n_σ = 1.25`, `r_μ = r_σ = 0.1`). The noisy network's activations are less stable than those of the network without BN, yet it trains about as fast as with BN (Fig. 2, `noisy-bn.webp`). The same noise stops the network without BN from training at all (p. 4).

**A second definition** (pp. 4-5): measure how much a layer's gradient changes when the earlier layers are updated. BN networks often show as much or more of this, strikingly so in 25-layer linear networks (Fig. 3).

**What this refutes and what it does not.** It refutes "BN helps because it keeps the first two moments stable". It does not refute every notion of covariate shift, it is one architecture family and dataset for the figure, and the noise is added after BN, so BN's other effects (scale, gradient projection) remain in the noisy network.

## 7. Smoothness of the loss

**Claim** (Santurkar et al. Sec. 3, pp. 5-6): BN makes the loss and its gradient change more slowly along training directions ("effective" Lipschitz and smoothness constants). **Measured** (Fig. 4, `landscape.webp`): at each step, loss variation and gradient change along the gradient direction, step length capped. Panel (c) is a maximum over sampled distances in one direction, not a Hessian bound.

**Theorem 4.1** (p. 8; proof p. 20). For one BN layer inserted after a linear layer, with `γ`, `β` held fixed:

```
‖∇_{y_j} L̂‖² ≤ (γ²/σ_j²) ( ‖∇_{y_j} L‖² − (1/m)⟨1, ∇_{y_j} L⟩² − (1/m)⟨∇_{y_j} L, ŷ_j⟩² )
```

**Reading (ours).** This is Pythagoras applied to section 3: at `ε = 0`, `J = (γ/σ)P`, and `‖Pg‖²` is `‖g‖²` minus the two removed components. Conditions that the prose must carry:

- The proof identifies the gradient at the BN network's output with the gradient at the plain network's activation. They are taken at the same point only if the two forward values agree (`γ = σ_j`, `β = μ_j`).
- The factor `γ²/σ_j²` can exceed 1. The bracket only shows that projection cannot lengthen a gradient.
- It concerns gradients with respect to one layer's **activations**. Theorem 4.4 moves to weights in a worst case over inputs.
- Theorem 4.2 (second order) assumes further conditions on the Hessian.

**Rival evidence.** Other `ℓ_p` normalisations, which leave distributions less stable than plain networks, give similar smoothing and speed (p. 7). The authors call BN's success possibly "somewhat serendipitous".

**Other explanations**, each partial:

| Hypothesis | Support | What it leaves out |
|---|---|---|
| Permits larger step sizes by stopping activations blowing up | [Bjorck et al.](https://arxiv.org/pdf/1806.02375) pp. 2-6: 110-layer ResNet, CIFAR-10. Unnormalised needs `η = 1e-4` and about 2,400 epochs; BN trains at 0.1 in 165. BN at 1e-4 performs no better than no BN; at 0.003 it lies between | One setup; no account of small-batch training |
| Downscales residual branches at start | [De and Smith](https://arxiv.org/pdf/2002.10444) pp. 1-7: in small batches, large rates are not the main benefit; a zero-initialised scalar ("SkipInit") trains very deep ResNets | Residual networks only. Contradicts Bjorck's emphasis in this regime. `initialisation` owns it |
| Automatic rate tuning | section 4 | Holds for layer norm too; convergence only |
| Length and direction decouple | [Kohler et al.](https://arxiv.org/pdf/1805.10694) pp. 1-2: faster rates proved for halfspace and Gaussian-input problems | Their own optimisation schemes, shallow models |
| Avoids rank collapse of representations | [Daneshmand et al.](https://arxiv.org/pdf/2003.01652) pp. 1-2: random deep linear networks, lower bound on rank | At initialisation; ReLU only empirically |

No row is the accepted explanation. Also [Yang et al. 2019](https://arxiv.org/pdf/1902.08129) (Theorem 3.9-3.10, p. 9): plain deep networks with BN have exploding gradients at initialisation, by `π/(π−1)` per ReLU layer for large batches. So "BN fixes exploding gradients" is false without residual connections; `initialisation` owns this.

## 8. Dependence on the batch

**Two different functions.** Training computes `x̂ = (x − μ_B)/s_B`; inference computes `(x − μ_pop)/s_pop`. They differ by an affine map per batch, `x̂_pop = r x̂_B + d` with `r = s_B/s_pop`, `d = (μ_B − μ_pop)/s_pop` ([Ioffe 2017](https://arxiv.org/pdf/1702.03275) p. 3).

**Worked example (ours).** The input `x = 2` in batch `(2, 4, 6, 8)` gives `x̂ = −1.342`; in batch `(2, 0, −2, −4)` it gives `+1.342`. If `μ_pop = 3`, `s_pop = 2` it gives `−0.5` at test time. Sign, not only size, depends on the neighbours.

**An example can never be far from its own batch (ours).** `|x̂_i| ≤ sqrt(m − 1)`. *Proof:* the other `m − 1` normalised values sum to `−x̂_i` and their squares sum to at most `m − x̂_i²`; Cauchy-Schwarz gives `x̂_i² ≤ (m − 1)(m − x̂_i²)`, so `x̂_i² ≤ m − 1`. ∎ At `m = 32` the bound is 5.57; at test time there is none.

**Noise.** For i.i.d. values with standard deviation `σ`, the batch mean has standard deviation `σ/sqrt(m)`: 0.18σ at `m = 32`, 0.71σ at `m = 2`. The noise acts as a regulariser ([paper](https://arxiv.org/pdf/1502.03167) p. 5; De and Smith p. 7: test accuracy peaks near normalisation batch 64 on CIFAR-10).

**The batch that matters** is the set sharing statistics (often one GPU's share), not the optimiser's batch. Gradient accumulation does not enlarge it (`effective-batch`, `accumulation`).

Measured costs:

- **Small batch** ([Wu and He](https://arxiv.org/pdf/1803.08494) Table 2, ResNet-50 ImageNet, validation error %, images per GPU 32/16/8/4/2): BN 23.6, 23.7, 24.8, 27.3, 34.7; group norm 24.1, 24.2, 24.0, 24.2, 24.1. Figure `batch-size.webp` is the matching curve from Wu and Johnson.
- **Which part of the damage** ([Wu and Johnson](https://arxiv.org/pdf/2105.07576) Fig. 5, p. 6, total batch 1024): at normalisation batch 2, evaluating with batch statistics of random batches costs far less than with population statistics, so train/test mismatch is a large part. Best validation error at 32-128.
- **Running averages can be stale** (their Table 1, p. 4): after 30 epochs at total batch 8192, error 52.8% with exponential averages against 39.42% with statistics recomputed from 10⁴ images; after 100 epochs, 24.0 against 23.73. About 10³ to 10⁴ images suffice.
- **Correlated batches** ([Ioffe 2017](https://arxiv.org/pdf/1702.03275) p. 5, Inception-v3): pairs from 16 labels in a batch of 32 gave 67.0% against 78.3% with i.i.d. batches; with batch renormalisation 78.6%. The model had overfitted to the batch composition. Groups of 4: BN 74.2%, renorm 76.5%.
- **Detection heads** (Wu and Johnson Table 3, p. 6): one image per GPU, box AP 30.7 with population statistics against 41.5 with batch statistics.
- **Shared layers over several domains** (their Table 5, p. 9): consistent treatment of statistics gives AP 39.1; mixed treatment 34.1 or 2.1.
- **Information leak.** A model can read which examples share a batch; contrastive learning needs shuffling or synchronisation (`moco`, `simclr`; noted by [Brock et al.](https://arxiv.org/pdf/2102.06171) p. 1).

**Fixes, with conditions.**

| Fix | Use when | Cost |
|---|---|---|
| Recompute population statistics (PreciseBN) | unstable validation, large total batch | extra forward passes (authors estimate 0.5% of training) |
| Synchronised BN | per-device batch too small | communication; still batch-dependent |
| Batch renormalisation | small or non-i.i.d. batches | two limits `r_max`, `d_max` to schedule; still degrades |
| Frozen BN (keep stored statistics) | fine-tuning with 1-2 images per device | no adaptation |
| Recompute on target data (AdaBN, cited in Wu and Johnson p. 10) | domain shift, enough target data | needs target data; can hurt (Table 4) |
| Switch to layer or group norm | batch 1, sequences, contrastive or per-example guarantees | lower accuracy than BN in many ConvNet settings |

## 9. Layer normalisation

In the batch norm chapter this is one short section: change the index set from "one feature over examples" to "one example over features". Sections 3 and 4 hold with that index set, except that invariance moves from a neuron to a weight matrix. Table (CNN tensor `B×C×H×W`; [Wu and He](https://arxiv.org/pdf/1803.08494) Fig. 2 and eqs. 3-7, pp. 3-4, figure `axes.webp`, where their `N` is our `B`):

| Method | Statistics pooled over | Number of (μ, σ) pairs | Train = test | Typical home and caveat |
|---|---|---|---|---|
| Batch | B, H, W | C | no | large-batch ConvNets |
| Layer | C, H, W | B | yes | sequences, transformers (over `d` only there, section 13) |
| Instance | H, W | B·C | yes | style transfer; drops per-channel contrast |
| Group (G groups) | C/G, H, W | B·G | yes | small-batch vision; G = 32 by default; G = 1 is layer, G = C instance |
| RMSNorm | as layer, no mean | B | yes | `block` owns it |
| Weight norm | none, divides by `‖w‖` | none | yes | Salimans and Kingma |

Wu and He Table 1, ResNet-50 ImageNet at 32 images per GPU, validation error: BN 23.6, LN 25.3, IN 28.4, GN 24.1.

**Worked example (ours).** For rows `(1,2,6), (5,4,0), (3,9,3)`: layer norm on row 1 gives `(−0.926, −0.463, 1.389)`; batch norm on column 1, values `(1,5,3)`, gives `(−1.225, 1.225, 0)`. Same table, different statistics.

## 10. Evidence

- **Original** (Ioffe and Szegedy Figs. 2-3, p. 7; modified Inception, ImageNet). Steps to reach 72.2%: Inception 31.0M, BN-Baseline 13.3M, BN-x5 2.1M, BN-x30 2.7M. Best accuracy: 72.2, 72.7, 73.0, 74.8%. Sigmoid nonlinearity with BN reaches 69.8%; without BN it stayed at chance. Single runs, several changes at once.
- **Ensemble**: 4.9% top-5 validation, 4.82% test (p. 8).
- **Without normalisation, ResNets.** [De and Smith](https://arxiv.org/pdf/2002.10444) Table 2 (ResNet50-V2, top-1 %, batch 256/1024/4096): BN 75.0, 74.9, 74.9; SkipInit 74.9, 74.6, 70.8; regularised SkipInit 75.6, 75.5, 72.7. Competitive at small batch, behind at large.
- **NFNets** ([Brock et al.](https://arxiv.org/pdf/2102.06171) pp. 1-6): no normalisation layers; adaptive gradient clipping, scaled weight standardisation, strong regularisation. Up to 8.7× faster to train than EfficientNet-B7 at equal accuracy; 86.5% top-1. It replaces what normalisation did with several separate devices, so it is not a removal of one layer.
- **Transformers** ([Zhu et al. 2025](https://arxiv.org/pdf/2503.10622) pp. 1-9, 19): replacing layer norm by `tanh(αx)` with learned `α` matched or beat it (ViT-B 82.8 against 82.3 after a rate search, Table 9). Removing the squashing (identity) diverged (Table 7). In ResNet-50, replacing **batch** norm the same way fell from 76.2 to 68.9% (Table 16, Appendix D). Preprint.

## 11. Limits and open questions

- No single accepted explanation (section 7); hypotheses were tested mostly on image classifiers.
- Exact invariance needs `ε = 0`; its consequences need plain SGD or their own analysis.
- Convergence theorems reach stationary points of smoothed networks.
- Batch dependence breaks per-example independence, with consequences for privacy-style per-example gradients, contrastive loss and serving (first is our remark; no source opened).
- Open: why normalised networks generalise better; whether the fast-equilibrium conjecture holds; what replaces BN in ConvNets without extra devices.

**Check yourself** (suggestions; do not print answers to course exercises).

1. A network is normalised and trained by SGD with decay. You double `η` and halve `λ`. What happens to the equilibrium angle, to `r*`, and to the time constant? (Angle and time constant unchanged since both depend on `ηλ`; `r*²` doubles and `r*` grows by `√2`, since `r*² ∝ sqrt(η/λ)`.)
2. New setting: an image-text dot product divides each embedding by its `ℓ2` norm (CLIP). Show the gradient reaching an embedding is orthogonal to it, and that longer embeddings turn more slowly.
3. Why is a batch of size 2 with `ε = 0` untrainable below the layer?

## 12. Appendix material

**A. Backward pass in full**: section 3 plus the paper's chain (p. 4).

**B. Equilibrium with varying `G`** (Wan et al. Theorem 1, p. 5). Assume `ηλ ≪ 1`, `E[‖g̃_t‖² | w_t] = L`, variance at most `V`, and `‖g̃_t‖² > l` with `l > 2(2ηλ/(1−2ηλ))² L`. Then `E[‖w_T‖² − sqrt(Lη/(2λ))]² ≤ (1 − 4ηλ)^T B₀ + Vη²/l` for a constant `B₀`. The inequality for `l` is reconstructed from extracted text; check eq. 17's page image before printing it.

**C. Weight normalisation** ([Salimans and Kingma](https://arxiv.org/pdf/1602.07868) pp. 2-3). `w = g v/‖v‖`. `L` is invariant to `‖v‖`, so `v` obeys section 4 exactly (ours: immediate from the theorem). No batch dependence and no noise; no control of activation mean.

## 13. Satellite: `layernorm`

Self-contained for the `layernorm` page (full). Suggested sections: the problem of batch statistics; definition and axes; backward pass; invariances; the role of epsilon; layer norm in a transformer; evidence and limits.

### Definition and axes

For one vector `x ∈ R^d` ([Ba et al.](https://arxiv.org/pdf/1607.06450) eq. 3, p. 2):

```
μ = (1/d) Σ_k x_k,   σ² = (1/d) Σ_k (x_k − μ)²
LN(x) = g ⊙ (x − μ)/sqrt(σ² + ε) + β,     g, β ∈ R^d
```

- Statistics are computed within one example; gain and offset are per feature and shared by all examples.
- Transformer input `X ∈ R^{B×N×d}`: statistics over the last axis only, so `μ, σ` have shape `B×N×1` and `g, β` shape `d` ([Zhu et al.](https://arxiv.org/pdf/2503.10622) p. 2). No token sees another token's statistics. Adds `2d` parameters.
- "Layer norm" in Wu and He's convolutional sense pools over `C, H, W`; in transformers (and in PyTorch `nn.LayerNorm(d)` applied to channels last) it pools over `d` alone. State which. PyTorch's rule: statistics over the last `len(normalized_shape)` dimensions, biased variance, `eps=1e-5`, same in training and evaluation (source `torch/nn/modules/normalization.py`, read locally).
- Ba et al.'s motivation: batch statistics depend on batch size, and in an RNN would need separate statistics per time step, failing for test sequences longer than training ones (pp. 1-3). The RNN form is `h_t = f(g/σ_t ⊙ (a_t − μ_t) + b)` (eq. 4).

### Backward pass

With `x̂ = (x − μ1)/s` and upstream gradient `q = ∂L/∂y`: apply section 3's proposition with `m = d` and `p = g ⊙ q`:

```
∂L/∂β = q        ∂L/∂g = q ⊙ x̂
∂L/∂x = (1/s) (p − mean(p)·1 − x̂ · mean(p ⊙ x̂))
```

(Summed over tokens for `∂β`, `∂g`.) At `ε = 0` this projects `p` off `span(1, x)` and divides by `σ`. So:

- The gradient reaching `x` sums to zero and is orthogonal to `x`.
- Spectral norm of `J` is `1/s` for `d ≥ 3` (when `σ > 0`). At `ε = 0` it is `sqrt(d)/‖x − μ1‖`.
- `d = 2`, `ε = 0`: `J = 0`. `d = 1`: output constant.

**Flag for `block`.** [Xiong et al.](https://arxiv.org/pdf/2002.04745) Lemma 3 (p. 6) states `‖J_LN(x)‖ = O(sqrt(d)/‖x‖)`, and `book/packs/block.md` section 6 quotes it. Their proof (pp. 12-13) bounds in terms of the **centred** vector `y = x(I − 11ᵀ/d)`. Since `‖y‖ ≤ ‖x‖`, the stated form does not follow for `x` with a large mean: `x = (101, 99, 101, 99)` has norm `sqrt(d)/‖y‖ = 1` but `sqrt(d)/‖x‖ = 0.01`. Write `‖x − μ1‖`, or say the mean is assumed near zero (ours).

### Invariance conditions

Let `z = xW` (row vector times matrix, one row of the table) and `LN(z)` with fixed `g, β`, and no bias before the norm unless stated.

| Transformation | LN unchanged? | Condition |
|---|---|---|
| `z → a z`, `a > 0` | yes | `ε = 0`; `a < 0` flips signs |
| `z → z + c1` | yes | any `ε` |
| `W → a W` (whole matrix) | yes | `ε = 0`; a bias before the norm must scale too |
| `W → W + v1ᵀ` | yes | any `ε`; adds `x·v` to every output |
| one output column `w_k → a w_k` | **no** | changes `μ, σ` shared by all outputs |
| one example `x → a x` | yes | `ε = 0`, no bias before the norm |
| dataset-wide recentring `x → x + c` | no | |
| one permutation of the features, with `g, β` permuted | permutes the output (ours) | equivariance |

Source: [Ba et al.](https://arxiv.org/pdf/1607.06450) Table 1 and eqs. 6-7 (p. 4); their `W` is written neuron-by-row, ours neuron-by-column. Batch norm in contrast: per-neuron weight scale yes, dataset recentring yes, single-example rescaling no.

Gradient consequences (ours): `⟨W, ∇_W L⟩_F = 0` and `(∇_W L) 1 = 0` (each row of the gradient sums to zero), but the per-column products `w_kᵀ∇_{w_k}L` are generally nonzero (in one random example: 3.47, −0.08, −1.68, −1.72, summing to zero). So under SGD `‖W‖_F` grows by Pythagoras, and the effective step statement applies to the matrix as a whole, not to each neuron.

### Epsilon

As in section 3: the constant direction is removed for every `ε`; scale invariance holds only approximately, with `⟨W, ∇_W L⟩ = Σ_tokens ε/(σ² + ε) · (∂L/∂x̂)·x̂` (ours, sum of section 4's identity). Shift invariance is exact for every `ε`. If `σ² ≪ ε` the layer is nearly linear: `x̂ ≈ (x − μ1)/sqrt(ε)`.

### Pre-LN boundary (checked against `block`)

`block.md` section 6 defines pre-LN as `x' = x + Attn(LN(x))`, `y = x' + FFN(LN(x'))`, plus a final LN. What layer norm's theory says there (ours):

- The norm's input is the residual stream, not the output of one matrix. Scaling one writer (say one `W_O`) changes the sum's proportions: **not invariant**. So the per-weight results of sections 4-5 do not transfer matrix by matrix, which is the spine's open point.
- **But the writers jointly are invariant.** With `ε = 0`, scale by `a > 0` all of: token and position embeddings, every attention `W_O` (and its bias), every MLP output matrix and bias. The stream scales by `a`; each sublayer reads `LN(stream)`, unchanged, and so writes `a` times as much; the final LN removes `a`. *Proof by induction over sublayers.* Hence `Σ_writers ⟨θ, ∇_θ L⟩ = 0`. Each term alone is nonzero.
- Numerical check (2 layers, `d = 6`, with gains and offsets): logits change by at most 4e-15 at `a = 10`; with `ε = 1e-5`, 5e-5 at `a = 10` and 7.3 at `a = 1e-3` (epsilon dominates a tiny stream); scaling one `W_O` alone changes logits by 14.6.
- **Tied input and output embeddings break it** (scaling the embedding also scales the output head): change 52 at `a = 10`.
- Shift: each writer's output can gain a constant across features without changing anything, so `∇_{W_O}L · 1 = 0`.
- Placement, depth, warmup and training evidence belong to `block`. One sentence here: the original transformer used post-LN; pre-LN moved the norm off the stream ([Xiong et al.](https://arxiv.org/pdf/2002.04745) pp. 2-4).

### Evidence and limits

- **Ba et al.** (p. 6): on order embeddings, LN reaches its best validation model in 60% of the baseline's time; caption retrieval R@1 46.6 → 48.5, image retrieval 37.8 → 38.9 (Table 2). Other experiments are recurrent. In ConvNets their preliminary result was that batch norm did better (Sec. 6.7, p. 10), which they attribute to units near image borders having different statistics.
- **What it does to values** ([Zhu et al.](https://arxiv.org/pdf/2503.10622) Figs. 2-4, pp. 3-4, `token-lines.webp`): affine for each token, but the slope `1/σ` differs by token, so pooled input-output pairs look S-shaped. This is the clearest correction to "layer norm is a linear rescaling".
- **It discards two numbers per token**, the mean and the spread (ours). It also magnifies small differences when `σ` is small (`attention.mdx` already uses this for parity, Chiang and Cholak).
- **It does not stabilise attention's rank collapse** (`block.md`, Dong et al.), and it keeps the dependence among features of one token.
- Does not by itself control the size of the residual stream in pre-LN (it normalises a copy).

## Figures

All crops are from the named PDFs; multi-panel figures were rearranged for 390 px (say "panels rearranged" in the caption). **Licences:** every arXiv source below except Wu and Johnson carries arXiv's non-exclusive distribution licence, which gives this book no reuse right; the copyright stays with the authors. Only `batch-size.webp` is CC BY 4.0. Treat the rest as credited quotation, **permission not obtained**; the owner decides before publication.

| File (`public/figures/`) | Caption (what to see, then credit) | Source and licence |
|---|---|---|
| `batchnorm/mnist-percentiles.webp` | (a) Test accuracy over steps with and without batch norm. (b, c) 15th, 50th and 85th percentiles of one sigmoid's input over training: steadier with batch norm. Stability and speed appear together here; neither is shown to cause the other. Ioffe and Szegedy (2015), Fig. 1, panels rearranged. | [1502.03167](https://arxiv.org/abs/1502.03167), arXiv non-exclusive |
| `batchnorm/noisy-bn.webp` | Top: training accuracy. Bottom: activation histograms over steps. Noise that keeps shifting the distributions barely slows the batch-normalised network. Santurkar et al. (2018), Fig. 2, rearranged. | [1805.11604](https://arxiv.org/abs/1805.11604), arXiv non-exclusive |
| `batchnorm/landscape.webp` | Loss range, gradient change and gradient change per distance along the step direction. Blue (batch norm) varies less. Measured along one direction with a capped step. Santurkar et al., Fig. 4, stacked. | same |
| `batchnorm/norm-equilibrium.webp` | ResNet-50 weight norm and turn angle per step, SGD (top) and momentum (bottom). Dashed lines are the equilibrium theory; the measured norm joins them after a transient. Wan et al. (2020), Fig. 2(b, c, e, f). | [2006.08419](https://arxiv.org/abs/2006.08419), arXiv non-exclusive |
| `batchnorm/batch-size.webp` | Error against normalisation batch size at fixed total batch. The red-blue gap is train/test mismatch, blue-green generalisation, green training noise. Wu and Johnson (2021), Fig. 5. | [2105.07576](https://arxiv.org/abs/2105.07576), CC BY 4.0 |
| `batchnorm/axes.webp` (use on both pages) | Blue cells share one mean and variance. Their `N` is our batch `B`; `C` is features. Wu and He (2018), Fig. 2, 2×2. | [1803.08494](https://arxiv.org/abs/1803.08494), arXiv non-exclusive |
| `layernorm/token-lines.webp` | Input (horizontal) against output of two ViT layer norms; one colour per token. Each token lies on a line, but slopes differ. Zhu et al. (2025), Fig. 4, left panels. | [2503.10622](https://arxiv.org/abs/2503.10622), arXiv non-exclusive |

`block` already holds `block/prenorm-layers.webp` (Xiong Fig. 1); link to `block` rather than copy it. An owner-licensed alternative to any crop is an own figure (issue #5).

## Not opened or not verified

- LeCun et al. 1998b and Lyu and Simoncelli are cited through Ioffe and Szegedy. Publication venues (ICML, NeurIPS, ICLR) are from arXiv headers where printed, otherwise unchecked.
- PyTorch behaviour is from the installed 2.15 source, not the web docs.
- Arora et al.'s Theorem 4.2 rate and conditions: statement only, proof unread. Wan et al.'s momentum theorem and `l` condition: from extracted text; view the page image before printing the formulas.
- Kohler, Daneshmand and instance-norm papers: introductions only. AdaBN (saved as `library/papers/adabn`) unread.
- Santurkar Theorems 4.2, 4.4, C.1 and Lemma 4.5: statements only.
- No source opened for privacy or per-example-gradient consequences of batch dependence.
- Figure licences: see above. No permission requested from any author.
