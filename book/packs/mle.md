# Source pack: `mle` (maximum likelihood estimation)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard and have the finisher check it. Numbers marked ours were computed for the pack (exact enumeration, quadrature, or 200,000 simulated samples where marked "simulated"). Page numbers are **PDF pages** of the files in section 14. [A] marks appendix material. log is natural.

## 0. Assignment and frame

- Tier full. `src/graph.ts`: "Maximum likelihood", question "How do we fit model parameters to observed examples?", needs `cross-entropy` and `sampling`.
- **Reader and voice.** A mathematics professor writing for a capable undergraduate (`docs/style/writing.md`). Technical headings, assumptions stated before the results that use them, no analogies.
- **Length.** Body about 6,000 words, a 30-minute read. Secondary material goes in appendices.

**Question.** The student can minimise log loss, but cannot say whether the parameters approach anything, how far off they are at n examples, or whether another method would do better.

**Essence** (two sentences, grounded in Freedman PDF p. 6, Duchi PDF pp. 381 and 398):

> **Maximum likelihood.** The maximum likelihood estimate solves an average score equation, so in a regular model with independent draws it fluctuates around the KL-closest parameter like a sample mean, with approximate covariance H⁻¹JH⁻¹/n. When the model is correct, H and J both equal the Fisher information I, and the covariance I⁻¹/n is the large-sample limit that no regular estimator improves on.

**Introduction must say, in this order.** (a) Likelihood is the model's probability or density of the observed data, read as a function of the parameter. (b) The problem: a maximiser is a random quantity, and we need its limit, its spread and its optimality. (c) The answers: consistency, asymptotic normality, the information bound. (d) The limit: all three need regularity, and under a wrong model the limit is a projection, not a truth.

**Corrections to the old plan entry.**
1. "The estimate is the root of an average score" holds for an interior maximiser of a differentiable log likelihood. It fails for boundary maxima, for uniform(0, θ) and for unbounded mixtures (section 9).
2. A correct model **implies** H = J. The converse is false: H = J can hold for a wrong model.
3. "No regular estimator does better" is the Hájek-Le Cam theorem, which was **not opened**. Only Duchi's summary (PDF p. 381) was. The Cramér-Rao bound, which is proved here, concerns unbiased estimators at finite n and is a different statement.
4. The entry's coverage figures (83.6% and 95.2% at n = 400) are replaced by 83.5% (exact) and 94.7% (simulated), section 10.
5. Murphy's Theorem 4.7.1 (PDF p. 185) assumes only identifiability. That is not enough (Hodges, Neyman-Scott, uniform). Do not copy it.
6. Entry section 8 (Fisher information in optimisation) is secondary and moves to an appendix.
7. Efron (1975) is an asymptotic calculation, not an experiment.
8. `src/graph.ts` says "maximize the observed data's probability". For continuous data it is a density. Report this, do not edit it in the drafting task.

**Boundaries** (checked against `book/packs/cross-entropy.md`).
- `cross-entropy` owns the decomposition E_p[−log q] = H(p) + KL(p‖q), maximum likelihood as KL projection, Gaussian noise → squared error, Bernoulli → logistic loss, direction of KL, zero counts and MAP. **Link, do not re-prove.** It explicitly hands `mle` two things: the history of likelihood, and the uniform convergence that makes sample minimisers converge.
- `logistic` owns existence, separation, calibration and the proportional regime (parameters growing with n). `linear` owns Gauss-Markov and least squares. `discriminative-generative` owns the Efron comparison in full. `em` owns latent-variable fitting. `gradients` owns steepest descent under a norm. `softmax` owns its gradient. `gpt` owns the token chain rule.

## 1. Sections and word budget

| # | Title | Words |
| --- | --- | --- |
| 1 | Introduction and history | 900 |
| 2 | The likelihood function and the maximum likelihood estimator | 900 |
| 3 | Consistency of the estimator | 600 |
| 4 | The score and the Fisher information | 700 |
| 5 | Asymptotic distribution of the estimator | 800 |
| 6 | Estimation under a misspecified model | 600 |
| 7 | Information bounds and efficiency | 700 |
| 8 | Standard errors and confidence intervals | 300 |
| 9 | Failures of the regularity conditions | 500 |
| 10 | Evidence: coverage and standard errors | 400 |
| 11 | Limits and open questions; check yourself | 300 |
| A | Appendix: Fisher information as a metric and the natural gradient | |
| B | Appendix: consistency for convex losses | |
| C | Appendix: the matrix information bound | |
| D | Appendix: quadratic log likelihoods | |

## 2. Introduction and history (section 1)

**Order of the argument.** `cross-entropy` showed that minimising average log loss fits the KL-closest model to the data distribution, if minimisers converge. That "if" is open. So is the error at finite n. State the essence, then list: what does θ̂ converge to; how fast; with what spread; can anything do better; what changes when the model is wrong.

Dated facts. Source is [Stigler 2007](https://arxiv.org/pdf/0804.2996) unless marked.

- **1769/1776, Lagrange**: for multinomial errors, the probability of the observations is largest when the probabilities equal the observed relative frequencies (PDF p. 2). He put a curve on those probabilities only afterwards and so arrived at moment estimates (p. 3).
- **1778, Daniel Bernoulli**: multiplied a curve's density values over observations and maximised the product (p. 3).
- **1809, Gauss**: took the posterior mode under a uniform prior. With normal errors this gave least squares (p. 3). This is a Bayesian argument.
- **1898, Pearson and Filon**: a Taylor expansion of a likelihood ratio, applied to any estimator. Their standard errors were wrong for moment estimates (pp. 3-5).
- **1912, Fisher**: an "absolute" criterion, still tacitly resting on inverse probability (p. 4).
- **1916**: the objection that for continuous data the maximised quantity is not a probability but a probability density, an infinitesimal one. Stigler (p. 4) reports it from Pearson's letter to Fisher, citing a footnote by Kirstine Smith. Section 2 answers it.
- **1922, Fisher**, "On the mathematical foundations of theoretical statistics": defines the method, separates likelihood from probability ([PDF pp. 19-20](http://hdl.handle.net/2440/15172), journal pp. 326-327) and withdraws his earlier use of inverse probability (p. 19). He writes that he is "not satisfied as to the mathematical rigour" of any proof he can offer (p. 16, journal p. 323). His belief that the method always yields a sufficient statistic was wrong (Stigler pp. 5-6, 17).
- **1925, Fisher**: an analysis-of-variance argument that Var(T) ≥ 1/I for consistent, asymptotically normal T (Stigler pp. 6-7). The argument is heuristic.
- **1930, Hotelling**: a proof of consistency and asymptotic normality that does not work as claimed (pp. 8-9).
- **1934-1949**: proofs by Doob (1934, 1936), Wald (1943, 1949) and Cramér (1946) (Stigler PDF p. 13; none opened).
- **1938/1948**: inconsistency with many nuisance parameters, Wald's letter, then Neyman and Scott (pp. 15-16).
- **1951/1953**: Hodges' superefficient estimator, published by Le Cam (pp. 2, 16).
- **1967, Huber; 1982, White**: the behaviour under a wrong model ([Freedman](https://www.stat.berkeley.edu/~census/mlesan.pdf) PDF p. 6; [Buja et al.](https://arxiv.org/pdf/1404.1578) PDF p. 4). Neither was opened.

Do not write "first" for Fisher's use of the word likelihood or for the information inequality. Edgeworth's partial anticipation is disputed. Stigler (p. 14) sees merit in the 1908-1909 work and none in the priority accusation. Omit unless one sentence is wanted.

## 3. Likelihood and the estimator (section 2)

### Assumptions A1-A2 (state before the definition)
- **A1, sampling.** X₁, …, Xₙ are independent draws from a distribution p.
- **A2, model.** A family {q_θ : θ ∈ Θ ⊂ ℝᵏ} of probability mass functions or densities, all with respect to one reference measure (counting or Lebesgue) that does not depend on θ.

**Definition.** For observed x₁, …, xₙ the **likelihood** is 𝓛(θ) = ∏ᵢ q_θ(xᵢ), the **log likelihood** ℓₙ(θ) = Σ log q_θ(xᵢ), and a **maximum likelihood estimate** θ̂ₙ is any maximiser. Likelihood is defined up to a positive factor free of θ. With average log loss Rₙ(θ) = −ℓₙ(θ)/n, θ̂ₙ minimises Rₙ ([Murphy](https://probml.github.io/pml-book/book1.html) PDF pp. 137-138; [Shalev-Shwartz and Ben-David](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf) PDF p. 345). For conditional models replace q_θ(xᵢ) by q_θ(yᵢ|xᵢ).

Independence is what turns a joint probability into a product, hence a sum of log scores. Without it use the chain rule (`gpt`).

### Likelihood is not probability
q_θ(x) as a function of x sums or integrates to 1. 𝓛(θ) as a function of θ need not, and is not a distribution over θ. Fisher: likelihood "is not a differential element, and is incapable of being integrated" and has no absolute measure (PDF p. 20). Only ratios 𝓛(θ₁)/𝓛(θ₂) are meaningful. A probability over θ needs a prior (`cross-entropy`, MAP).

**Exact worked example (ours).** Ten ordered tosses with seven heads. 𝓛(θ) = θ⁷(1−θ)³.
- Summed over the 2¹⁰ possible sequences at fixed θ: 1.
- Integrated over θ ∈ [0, 1] at the fixed sequence: B(8, 4) = 7! 3!/11! = 1/1320.
- 𝓛(0.7)/𝓛(0.5) = 0.7⁷ · 0.3³ · 2¹⁰ = 2.277.
- ℓ′ = 7/θ − 3/(1−θ) = 0 gives θ̂ = 0.7; ℓ″ < 0, so it is the maximum.
- Recording only the count multiplies 𝓛 by C(10, 7) = 120 and changes nothing about θ̂ or any ratio.

### Invariance under reparametrisation
If φ = g(θ) with g one-to-one, then φ̂ = g(θ̂). Proof: the likelihood in φ is 𝓛(g⁻¹(φ)), so the two functions take the same values at corresponding points. Fisher contrasts this with a posterior mode, which moves with the scale (PDF p. 20; his Bayes example with sin θ = 2p − 1 is on p. 18).

### Densities: the correct objective
For continuous X, P(X = x) = 0 at every point, so the objective is the product of **densities** (SSBD PDF p. 344). Three facts make this legitimate (ours, standard).
1. If q_θ is continuous at xᵢ, then P_θ(|X − xᵢ| ≤ δ/2) = q_θ(xᵢ) δ + o(δ). The probability of the δ-cells around the data is δⁿ ∏ q_θ(xᵢ)(1 + o(1)), and δⁿ does not depend on θ.
2. A change of variables y = h(x), with h smooth, invertible and free of θ, multiplies each density by 1/|h′(xᵢ)|. The value of ℓ changes; θ̂ does not. So a log likelihood can be positive, and its value alone means nothing.
3. The approximation in point 1 is for **fixed** θ and is not uniform in θ. A density that can grow arbitrarily narrow makes the product unbounded, while the probability of rounded data ∏ P_θ(cell) never exceeds 1 (section 9).

Do **not** write KL(empirical ‖ q_θ) for a density model: the empirical measure has no density, and the divergence is infinite. Say instead that Rₙ(θ) is the empirical version of R(θ) = E_p[−log q_θ(X)], which equals a θ-free constant plus KL(p‖q_θ) when p has a density and the integrals are finite (`cross-entropy` owns this). Murphy eqs. 4.13-4.15 (PDF p. 139) state the discrete identity; do not apply it to densities.

### Second exact example: the Gaussian
μ̂ = x̄ and σ̂² = (1/n) Σ (xᵢ − x̄)² (SSBD p. 344; [Bishop](https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) PDF p. 47). Figure 1 shows the likelihood as a product of density heights.
- Σ (xᵢ − x̄)² = Σ (xᵢ − μ)² − n(x̄ − μ)². Taking expectations gives nσ² − σ², so E σ̂² = (n−1)σ²/n (Bishop eq. 1.58, PDF p. 48).
- At n = 2 the expected estimate is half the truth. Figure 2.

So a maximum likelihood estimate can be biased at every finite n and still consistent. Invariance does not preserve unbiasedness.

## 4. Consistency (section 3)

Population loss R(θ) = E_p[−log q_θ(X)].

- **A3, identification of the target.** R is finite on Θ and has a unique minimiser θ*. If p = q_θ₀ then θ* = θ₀, provided q_θ ≠ q_θ₀ as distributions for θ ≠ θ₀ (**identifiability**), by Gibbs' inequality.
- **A4, compactness and envelope.** Θ is compact, θ ↦ log q_θ(x) is continuous for p-almost every x, and E_p sup_θ |log q_θ(X)| < ∞.

**Theorem 1.** Under A1-A4 every sequence of maximisers satisfies θ̂ₙ → θ* almost surely.

**Proof (ours presentation of the standard argument).**
1. By the uniform strong law, supθ |Rₙ(θ) − R(θ)| → 0 almost surely. Its conditions are exactly compactness, continuity and an integrable envelope (Ferguson's Theorem 16(a), used in this form by [Geyer](https://arxiv.org/pdf/1206.4762) PDF p. 22).
2. R is continuous by dominated convergence.
3. Fix ε > 0. The set {‖θ − θ*‖ ≥ ε} is compact and excludes the unique minimiser, so γ = min over it of R(θ) − R(θ*) is positive.
4. For large n, sup |Rₙ − R| < γ/2. Then R(θ̂ₙ) < Rₙ(θ̂ₙ) + γ/2 ≤ Rₙ(θ*) + γ/2 < R(θ*) + γ.
5. Hence ‖θ̂ₙ − θ*‖ < ε. ∎

**Say which step matters.** Pointwise convergence Rₙ(θ) → R(θ) at each θ is the ordinary law of large numbers and is **not** enough: θ̂ₙ is chosen after seeing the data, so it can sit where the sample loss is still far from its limit. The mixture example in section 9 is one such case.

**Limits of the conditions.** A4 excludes Bernoulli with Θ = [0, 1], where log θ is not integrable as an envelope. There consistency is immediate from θ̂ = x̄ → θ. Open or unbounded Θ needs another argument; convex losses have a clean one (Appendix B).

## 5. Score and Fisher information (section 4)

**Definitions.** The **score** is s_θ(x) = ∇_θ log q_θ(x). The **Fisher information** of one observation is I(θ) = E_θ[s_θ s_θᵀ], expectation under q_θ (Fisher's terms; [Duchi](https://web.stanford.edu/class/stats311/lecture-notes.pdf) eq. 15.1.1, PDF p. 379). An interior maximiser solves the **score equation** Σ s_θ̂(xᵢ) = 0. Consistency gives no rate; the fluctuation of this sum does.

**Proposition 1 (information identity).** If ∫ q_θ dx = 1 may be differentiated twice under the integral, then E_θ s_θ = 0 and I(θ) = Var_θ(s_θ) = −E_θ[∇² log q_θ(X)].

**Proof** (Duchi PDF pp. 379-380).
- E_θ s_θ = ∫ (∇q_θ/q_θ) q_θ = ∇∫q_θ = ∇1 = 0.
- ∇² log q_θ = ∇²q_θ/q_θ − s_θ s_θᵀ.
- Take E_θ. The first term is ∫∇²q_θ = 0. ∎

Separate the three objects: the information identity needs the expectation under **the same** θ that appears in the score; a data distribution p ≠ q_θ breaks it (section 6). `policy-gradients` relies on E_θ s_θ = 0.

**n observations.** The scores add and are independent with mean zero, so Iₙ(θ) = nI(θ).

**Reparametrisation.** For scalar φ with θ = θ(φ), I_φ = I_θ (dθ/dφ)². Information belongs to a parametrisation: Bernoulli has I_p = 1/(p(1−p)) and, in the logit, p(1−p) (Duchi Example 15.1.2, PDF p. 380).

**Exact values (ours, one line each; check).**

| model | score | I(θ) |
| --- | --- | --- |
| Bernoulli(θ) | (x−θ)/(θ(1−θ)) | 1/(θ(1−θ)) |
| N(μ, v), in (μ, v) | ((x−μ)/v, −1/(2v) + (x−μ)²/(2v²)) | diag(1/v, 1/(2v²)) |
| Hardy-Weinberg, allele count K | (K−2θ)/(θ(1−θ)) | 2/(θ(1−θ)) |
| Cauchy location | 2(x−θ)/(1+(x−θ)²) | 1/2 |

**Fisher's pair (figure 3).** The Cauchy density 1/(π(1+x²)) and the normal with variance 2 both have information 1/2 per observation about their centre (Fisher PDF p. 15, journal p. 322, "equal intrinsic accuracy"). For the normal the sample mean attains variance 2/n. For the Cauchy the mean of n observations has the same distribution as one observation, so it never improves (same page), while maximum likelihood attains 2/n asymptotically. The median has asymptotic variance π²/(4n) (Fisher gives the standard error π/(2√n)), an efficiency of 8/π² = 0.811 (ours).

**Proposition 2 (curvature of KL).** Under A5 and A6 below, KL(q_θ‖q_θ+h) = ½ hᵀ I(θ) h + o(‖h‖²) (Duchi Proposition 15.3.2, PDF p. 382, proof sketched p. 383).
**Proof (ours, completes the sketch).** g(h) = E_θ[−log q_θ+h(X)] + E_θ[log q_θ(X)] has g(0) = 0. The envelope lets us differentiate under E_θ: ∇g(0) = −E_θ s_θ = 0 and ∇²g(0) = I(θ), with ∇²g continuous. Apply Taylor's theorem. ∎

## 6. Asymptotic distribution (section 5, the main result)

- **A5, local regularity.** θ* is in the interior of Θ. log q_θ(x) is twice continuously differentiable for θ in a neighbourhood N of θ*. E_p sup_N ‖∇² log q_θ(X)‖ < ∞. E_p‖s_θ*(X)‖² < ∞. H = −E_p[∇² log q_θ*(X)] is positive definite.

Define J = E_p[s_θ* s_θ*ᵀ]. On a convex neighbourhood, ‖s_θ‖ ≤ ‖s_θ*‖ + radius × (Hessian envelope), so differentiation under E_p is justified, ∇R(θ*) = −E_p s_θ* = 0, and J is the covariance of the score.

**Theorem 2.** Under A1, A2, A5, and if θ̂ₙ → θ* in probability,

√n(θ̂ₙ − θ*) → N(0, H⁻¹JH⁻¹) in distribution. (1)

No assumption that p belongs to the model.

**Proof.**
1. Let B ⊂ N be a closed ball about θ*. With probability tending to 1, θ̂ₙ is inside B, so Sₙ(θ̂ₙ) = 0, where Sₙ(θ) = (1/n) Σ s_θ(Xᵢ).
2. Taylor with integral remainder: 0 = Sₙ(θ*) − H̃ₙ(θ̂ₙ − θ*), where H̃ₙ = −∫₀¹ (1/n) Σ ∇² log q_{θ*+t(θ̂−θ*)}(Xᵢ) dt.
3. The uniform law on B, continuity of θ ↦ −E_p∇² log q_θ and θ̂ₙ → θ* give H̃ₙ → H in probability. So H̃ₙ is invertible with probability tending to 1.
4. √n(θ̂ₙ − θ*) = H̃ₙ⁻¹ · √n Sₙ(θ*).
5. The central limit theorem gives √n Sₙ(θ*) → N(0, J). Slutsky's theorem gives (1). ∎

Tempting and wrong: a "mean value theorem" with one intermediate point for a vector-valued gradient. The integral form in step 2 avoids it. Duchi's heuristic version is on PDF p. 398; Geyer's version, for the correct model with assumptions (a)-(e), is Appendix C, PDF pp. 20-22. Huber's theorem as paraphrased by Freedman (PDF p. 6) matches (1), and Huber needs weaker smoothness.

**The idea in one line.** The estimator's error is approximately an average of the independent terms H⁻¹ s_θ*(Xᵢ). J says how much each term fluctuates, H how sharply the loss curves.

- **A6, correct specification.** p = q_θ₀ with θ₀ interior, the model identifiable, and ∫ q_θ differentiable twice under the integral near θ₀.

**Corollary.** Under A6, θ* = θ₀ and H = J = I(θ₀), so √n(θ̂ₙ − θ₀) → N(0, I(θ₀)⁻¹).

**Exact examples.**
- Bernoulli: θ̂ = x̄ has variance exactly θ(1−θ)/n = 1/(nI) at every n. With 7 heads in 10, the estimated standard error is √(0.21/10) = 0.145 and the 95% interval 0.7 ± 1.96 × 0.145 = [0.416, 0.984].
- Gaussian variance: exact Var(σ̂²) = 2(n−1)σ⁴/n², so n Var → 2σ⁴ = 1/I_vv (ours, chi-square variance).
- Delta method (ours, standard): for smooth g, √n(g(θ̂) − g(θ*)) → N(0, ∇gᵀ V ∇g), with V the covariance in (1).

## 7. Misspecification (section 6)

**Definition.** The model is **misspecified** if p ≠ q_θ for every θ. Then θ* is the KL-closest parameter (`cross-entropy`), H is the curvature of the loss, J the variance of the score, and the two differ in general. H⁻¹JH⁻¹ is the **sandwich** covariance (Freedman PDF p. 2; [Buja et al.](https://arxiv.org/pdf/1404.1578) PDF pp. 2, 15).

**Running example (ours; continues `cross-entropy`).** Hardy-Weinberg model: each individual's count K of allele A is Binomial(2, θ), so the genotype probabilities for K = 2, 1, 0 are θ², 2θ(1−θ), (1−θ)². Counts (6, 1, 3), as in `cross-entropy`.
- θ̂ = mean(K)/2 = 13/20 = 0.65.
- J = Var(K)/(θ(1−θ))², H = 2/(θ(1−θ)), so the sandwich is H⁻¹JH⁻¹ = **Var(K)/4**.
- The model claims 1/I = θ(1−θ)/2.
- With the observed frequencies: Var(K) = 0.81, sandwich 0.2025, model 0.11375. Ratio J/H = 1.780.
- Standard errors at n = 10: model 0.107, sandwich 0.142.

The excess of the sandwich over the model variance is the excess of Var(K) over the binomial value 2θ(1−θ). The result can be checked directly, since θ̂ is half a sample mean.

**Second example (the entry's).** Exponential model λe^(−λx) fitted to Gamma(shape 1/2, scale 2) data, mean 1 and variance 2. λ̂ = 1/x̄, λ* = 1, H = 1, J = 2. The model claims asymptotic variance 1; the truth is 2 (ours).

**What the sandwich does not do.** It gives the spread of θ̂ about θ*. It does not make θ* the quantity you wanted.
- Freedman's example (PDF p. 6): true logit P(Y=1) = −3x + 0.5x², x spread over [0, 10], a linear logit fitted. The fit is about a = −5, b = 1, "concluding" that the logit rises by 1 per unit of x everywhere, while the true slope is −3 + x, from −3 to 7. Our population projection for x uniform on [0, 10] is a = −5.37, b = 0.95. Robust standard errors only change the confidence in the wrong slope.
- With inputs, θ* depends on the input distribution (figure 4; Buja PDF pp. 9-10).
- Freedman's assumption: the sandwich algorithm is applied widely beyond Huber's i.i.d. theorem (PDF p. 6). With non-identically distributed responses a common θ* exists only by assumption (p. 4).

## 8. Information bounds and efficiency (section 7)

**Theorem 3 (Cramér-Rao).** Let T be an unbiased estimator of a differentiable scalar φ(θ) from one observation (which may be a whole sample), with finite variance, I(θ) invertible, and differentiation of ∫ T q_θ under the integral. Then Var_θ(T) ≥ ∇φᵀ I⁻¹ ∇φ. For n independent observations replace I by nI (Duchi Proposition 15.2.1, PDF p. 381).

**Proof** (PDF pp. 381-382).
1. Cov(T, s_θ) = ∫ T ∇q_θ = ∇∫T q_θ = ∇φ.
2. For any vector a, 0 ≤ Var(T − aᵀs_θ) = Var T − 2aᵀ∇φ + aᵀIa.
3. Take a = I⁻¹∇φ. ∎

Equality needs T − φ to be a linear function of the score. The sample mean for Bernoulli and Gaussian attains it. With bias b(θ), scalar case: Var(T) ≥ (1 + b′(θ))²/(nI) (ours, set φ = θ + b). A biased estimator can have smaller mean squared error than the bound for unbiased ones (Murphy PDF p. 191 decomposes MSE = variance + bias²).

Murphy PDF p. 190 says the MLE "achieves the Cramér Rao lower bound, and hence has the smallest asymptotic variance of any unbiased estimator". Keep the two claims apart: the finite-n bound is about unbiased estimators, and the MLE is generally biased.

**Theorem 4 (superefficiency, Hodges).** Draws from N(θ, 1). Let T = x̄ if |x̄| ≥ n^(−1/4), and αx̄ otherwise. Then √n(T − θ) → N(0, 1) for θ ≠ 0 and N(0, α²) for θ = 0 (Stigler PDF p. 2, figure 1).
**Proof (ours).** For θ ≠ 0, x̄ → θ, so the probability of |x̄| < n^(−1/4) tends to 0 and T = x̄. For θ = 0, |x̄| < n^(−1/4) means |√n x̄| < n^(1/4), whose probability tends to 1. ∎

So "asymptotic variance at least I⁻¹" is **false** for arbitrary estimators. Le Cam proved that the set of parameters where this can happen has Lebesgue measure zero (Stigler p. 16). The price is paid nearby. With α = 0, n × MSE (ours, quadrature; the MLE has exactly 1 everywhere):

| n | at θ = 0 | worst θ near 0 |
| --- | --- | --- |
| 100 | 0.019 | 5.6 |
| 10⁴ | about 10⁻²¹ | 68.9 |
| 10⁶ | about 0 | 858 |

**Regular estimators and efficiency.** In a locally asymptotically normal experiment with nonsingular information $I$, a root-$n$ estimator is regular if its error, centred at the local parameter $\theta+h/\sqrt n$ and scaled by $\sqrt n$, has the same limiting law for every fixed $h$. Hodges' estimator fails this condition. [Hájek (1970), pp. 324-325, conditions (2)-(3) and conclusion (4)](https://link.springer.com/content/pdf/10.1007/BF00533669.pdf) shows that each regular limit law is the convolution of $N(0,I^{-1})$ and an additional law. When the limit has finite covariance, the additional law contributes a positive semidefinite covariance. An MLE that is regular and attains the normal limit with covariance $I^{-1}$ is asymptotically efficient in this sense. The convolution theorem concerns limiting laws. It gives no finite-sample variance bound for biased estimators.

## 9. Standard errors and intervals (section 8)

The covariance in (1) is unknown. Plug in at θ̂:

| estimate of Cov(θ̂) | formula | valid for | cost and use |
| --- | --- | --- | --- |
| expected information | I(θ̂)⁻¹/n | correct model | needs the integral; lowest noise |
| observed information | Ĥ⁻¹/n, Ĥ = −(1/n)Σ∇² log q_θ̂(xᵢ) | correct model | one Hessian |
| outer product of scores | Ĵ⁻¹/n, Ĵ = (1/n)Σ s sᵀ | correct model | gradients only |
| sandwich | Ĥ⁻¹ĴĤ⁻¹/n | θ̂ about θ*, i.i.d. data | use when the model is in doubt |
| bootstrap | refit on resamples | same target | many refits |

Sources: Freedman PDF p. 2; Buja PDF pp. 16-17; Murphy PDF pp. 186-188. Under a wrong model the first three are generally wrong. The sandwich can be inefficient under a correct model and is sensitive to heavy tails (Buja PDF p. 4). Freedman's view (PDF p. 1): if the model is nearly correct the usual errors are too, and if it is badly wrong the parameter is of doubtful meaning. Present this as his argument.

**Interval** θ̂ⱼ ± 1.96 se is approximate. It needs θ* interior and n large enough for the quadratic approximation. A 95% confidence procedure covers in 95% of repeated samples; it is not a probability statement about θ for the observed data (Murphy PDF p. 188).

## 10. Failures of the regularity conditions (section 9)

Organise by the assumption that fails.

**Boundary maximum (A5, interior).** All tosses heads: θ̂ = 1, ℓ′ ≠ 0, the estimated standard error is 0 and the interval is the single point {1}. In the logit no finite maximiser exists. Separation: `logistic`.

**Support depends on θ (differentiation under the integral).** Uniform(0, θ): 𝓛 = θ⁻ⁿ for θ ≥ max xᵢ, so θ̂ = max xᵢ, never a root of the score. P(n(θ−θ̂)/θ > t) = (1 − t/n)ⁿ → e^(−t). The rate is 1/n, not 1/√n, and the limit is exponential (ours, standard).

**Unbounded likelihood (A4).** Two-component Gaussian mixture: put one mean on a data point xᵢ and let its standard deviation σ → 0. That point's density term grows like 1/σ while the other component keeps every other point's density positive, so 𝓛 → ∞ ([Bishop](https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) eq. 9.15, PDF p. 454; figure 5). No global maximiser exists. A single Gaussian does not do this for two or more distinct points, since the other factors vanish exponentially. In practice one takes an interior local maximum, constrains σ, or adds a prior (Bishop p. 454; Stigler p. 16; `em`). Kiefer and Wolfowitz are credited by Le Cam's speculation only (Stigler p. 16).

**Number of parameters grows with n (fixed k).** Neyman-Scott: X_ij ~ N(μⱼ, σ²), i = 1, 2, j = 1..n. Then μ̂ⱼ = (X_1j + X_2j)/2 and σ̂² = (1/(4n)) Σ (X_1j − X_2j)². Since E(X_1j − X_2j)² = 2σ², σ̂² → σ²/2 (ours proof; result Stigler p. 16). More data do not help, because each new pair brings a new parameter.

**Not identifiable or singular information (A3, A5 positive definite).** If two parameters give the same distribution, θ̂ has no limit point to converge to and H or I can be singular. Mixtures have K! relabellings (Bishop p. 454); a ReLU network is unchanged by rescaling adjacent layers (ours, standard). Theorem 2 then does not apply to the parameters, though the fitted distribution may still behave well.

## 11. Evidence (section 10)

Theory predicts: intervals from the correct covariance reach nominal coverage as n grows; model-based intervals under misspecification do not.

**Coverage, nominal 95% (ours).** Hardy-Weinberg model fitted to population probabilities (0.3, 0.1, 0.6) for K = 0, 1, 2, so θ* = 0.65. Exact, by enumerating all samples.

| n | model interval | sandwich interval |
| --- | --- | --- |
| 10 | 83.3 | 86.6 |
| 100 | 85.1 | 94.6 |
| 400 | 85.1 | 94.9 |

The model interval has limit 2Φ(1.96/√1.780) − 1 = 85.8%: more data do not repair it. At n = 10 both fall short.

Exponential model on Gamma(1/2, 2) data:

| n | model (exact) | sandwich (simulated) |
| --- | --- | --- |
| 25 | 84.5 | 92.2 |
| 100 | 83.7 | 94.1 |
| 400 | 83.5 | 94.7 |

Limit of the model interval: 2Φ(1.96/√2) − 1 = 83.4%.

**Correct model, finite n (ours, exact).** Coverage of the interval θ̂ ± 1.96 √(θ̂(1−θ̂)/n) for a binomial proportion:

| n | θ | coverage |
| --- | --- | --- |
| 10 | 0.5 | 89.1 |
| 20 | 0.1 | 87.6 |
| 100 | 0.05 | 87.7 |
| 100 | 0.5 | 94.3 |
| 1000 | 0.01 | 92.7 |

"Asymptotically correct" gives no n. Geyer (PDF p. 1) argues that the practical check is simulation. Murphy PDF p. 189 also warns about this interval.

**Real data** (Buja et al., Table 1, PDF p. 5): linear regression of homeless counts on 505 Los Angeles census tracts. This is maximum likelihood under Gaussian noise of fixed variance for the slopes.

| term | SE from the linear model | x-y bootstrap | sandwich |
| --- | --- | --- | --- |
| MedianIncome | 0.187 | 0.114 | 0.108 |
| PercVacant | 0.901 | 1.385 | 1.363 |
| PercIndustrial | 0.321 | 0.577 | 0.592 |

The two model-robust estimates agree with each other and differ from the model's, in both directions. PercIndustrial's t value falls from 2.82 to 1.53. **Limit:** the truth is unknown, so this shows disagreement, not coverage.

**Efficiency against a rival** (calculation; [Efron 1975](https://www.jstor.org/stable/2285453), PDF pp. 2-3). Two Gaussian classes with equal covariance and equal priors. Logistic regression maximises only the conditional likelihood of labels given inputs. Its asymptotic relative efficiency against fitting the joint Gaussian model is 0.899, 0.641 and 0.343 at Mahalanobis separation 2, 3 and 4. The gain holds when the Gaussian model is correct; Efron argues logistic regression is more robust in theory. One paragraph, then `<Link id="discriminative-generative" />`.

**Not found:** no experiment opened here tests these asymptotics on neural networks. Do not claim that any does.

## 12. Limits, open questions, check yourself (section 11)

- All results are for fixed k as n → ∞. `logistic` covers k/n fixed. Overparametrised models are outside every theorem here.
- Consistency is for global maximisers. Gradient training returns some approximate stationary point.
- Independence is assumed. Time series and clustered data need other limit theorems (Freedman PDF p. 5 on clusters).
- θ* answers "closest in KL", which need not be the best for the decision at hand (`cross-entropy`).

**Check yourself (ours).**
1. Poisson(λ) data. Find λ̂, I(λ) and a 95% interval. If the data are overdispersed with variance 3 × mean, how wrong is the model's standard error? (λ̂ = x̄, I = 1/λ, sandwich = Var X, so the true standard error is √3 times the claimed one.)
2. Laplace noise with density e^(−|y−μ|/b)/(2b). What is μ̂? (The median; `recipe` already states absolute error.) Which assumption of Theorem 2 fails? (Twice differentiability; the median is still asymptotically normal by another argument.)
3. Uniform(0, θ) with 2x̄ as estimator. Compare its mean squared error with the MLE's. (θ²/(3n) against 2θ²/((n+1)(n+2)).)
4. A regression fits a straight line to μ(x) = x². Inputs uniform on [0, 1], then on [1, 2]. What is θ* in each? (Slopes 1 and 3, intercepts −1/6 and −13/6.)

## 13. Appendices

### A. Fisher information as a metric; natural gradient; the empirical Fisher
By Proposition 2 a small step h changes the distribution by KL ≈ ½hᵀIh. Minimising gᵀh subject to ½hᵀIh ≤ ε gives, by a Lagrange multiplier, h ∝ −I⁻¹g (ours, I invertible). This is the **natural gradient** ([Kunstner et al.](https://arxiv.org/pdf/1905.12558), PDF p. 4; they credit Amari 1998). For a general steepest-descent treatment link `gradients`.

Three matrices, with different names across fields (Table 1, PDF p. 4):
- **Fisher**: expectation over y drawn **from the model**, for each input.
- **Observed information**: −Σ∇² at the observed data. Murphy calls this the "empirical" FIM (PDF p. 185).
- **Empirical Fisher** (machine-learning usage): Σ s(yₙ|xₙ) s(yₙ|xₙ)ᵀ at the **training labels**. It is not a Monte Carlo estimate of the Fisher (PDF p. 2).

The empirical Fisher matches the Fisher near a minimum only with a correct model and enough data (PDF p. 7). Elsewhere it can distort the descent direction, already in least squares (figure 6; PDF pp. 2, 8). Scope: full-batch, the paper's simple problems. Its authors suggest, as an open explanation, that methods using it adapt to gradient noise, not curvature (pp. 8-9). Also: in exponential-family output layers the Fisher equals the generalised Gauss-Newton matrix (Proposition 1, p. 5).

### B. Consistency for convex losses (ours, standard)
Suppose θ ↦ −log q_θ(x) is convex on an open convex Θ ⊂ ℝᵏ, R is finite, and θ* is its unique minimiser. Then, with probability tending to 1, Rₙ has a minimiser and every minimiser tends to θ*.
Proof: take a small closed ball B about θ*. Pointwise convergence of convex functions is uniform on compact sets (standard convex-analysis lemma, not opened), so Rₙ on the sphere ∂B exceeds Rₙ(θ*) for large n. By convexity a function that rises from the centre to the sphere keeps exceeding its central value outside. So all minimisers lie in B. No compactness of Θ and no envelope is needed. Covers canonical exponential families.

### C. Matrix information bound
For unbiased T of θ ∈ ℝᵏ, Cov(T) − I⁻¹ is positive semidefinite (Duchi Corollary 15.2.2, PDF p. 381). Proof: apply Theorem 3 to aᵀT for every a.

### D. Quadratic log likelihoods (Geyer, PDF pp. 1-2)
If ℓ(θ) = U + Zᵀθ − ½θᵀKθ with K constant and positive definite, then θ̂ = K⁻¹Z and θ̂ ~ N(θ, K⁻¹) **exactly** (eqs. 1-3; proof is his Corollary 3.2, not read here). So approximate normality follows from the log likelihood being nearly quadratic, with no need for independence or n → ∞ as such. This is a second view of Theorem 2.

## Preservation requirements

- There is no `book/chapters/mle.mdx`, so there are no section ids, interactive figures, examples, `book/exercises/mle.yaml` entry or browser-test text to keep (searched `src/`, `tests/`, `scripts/`, `tools/`).
- Keep the id `mle`. `src/graph.ts` lists it as a need of `priors-map`, `recipe`, `logistic` and `em`.
- Text elsewhere that the chapter must support: `gpt` to `mle` connection ("Next token training is maximum likelihood, split by the chain rule"); `policy-gradients` to `mle` ("Both follow the gradient of a log probability"); `logistic.mdx` (product of Bernoulli probabilities); `recipe.mdx` (squared and absolute error from noise models); `em.mdx` (a bell shrinking onto one point); `book/chapter-plans/mle.md` usage line ("Turn independent likelihood factors into summed log scores").
- `cross-entropy` promises that `mle` proves convergence of the minimisers (Theorem 1 does) and tells the history of likelihood.

## Figures

In `public/figures/mle/`. All under 120 KB and checked at about 358 px width. Small axis labels in figures 3 and 4 are readable but small. **None has a confirmed open licence**; the owner should decide, or the figures can be redrawn.

| # | file | section | licence or gap |
| --- | --- | --- | --- |
| 1 | `bishop-likelihood-heights.webp` | 2 | © 2006 Springer, all rights reserved; the front matter excepts only brief excerpts for reviews or scholarly analysis |
| 2 | `bishop-variance-bias.webp` | 2 | same |
| 3 | `fisher-equal-information.webp` | 4 | published 1922, public domain in the US; Fisher died 1962, so protected in life-plus-70 countries until the end of 2032. The scan is from JSTOR, with its own terms |
| 4 | `buja-regressor-distribution.webp` | 6 | arXiv non-exclusive distribution licence 1.0, which grants no reuse to others |
| 5 | `bishop-mixture-singularity.webp` | 9 | as figure 1 |
| 6 | `kunstner-empirical-fisher.webp` | A | arXiv non-exclusive distribution licence 1.0 |

Captions and notation:
1. "Likelihood of a Gaussian as a product of density heights. Black points are data, the red curve is the density at one parameter value, and the likelihood is the product of the heights at the blue points. Bishop 2006, figure 1.14." His N(x_n | μ, σ²) is our q_θ(xᵢ).
2. "Why the fitted variance is too small. Green: the true density. Red: fits to three samples of two points (blue). Each fitted bell is centred on its own sample mean, so its spread misses the distance to the true mean. Bishop 2006, figure 1.15."
3. "Two densities with the same Fisher information about their centre: A, Cauchy; B, normal with variance 2. Fisher 1922, figure 1."
4. "Best linear fit under two input distributions. Top: a curved mean function gives two different slopes. Bottom: a linear one gives the same line. Buja et al., figure 2, panels stacked." Their μ(X) is the conditional mean.
5. "A mixture likelihood without a maximum: one component narrows onto a single point and its density grows without bound. Bishop 2006, figure 9.7."
6. "Linear least squares. Top: data and the vector field of gradient descent (GD). Bottom: natural gradient (NGD) and preconditioning by the empirical Fisher (EF); the star is the optimum. Kunstner, Balles and Hennig, figure 1, four panels rearranged two by two."

## 14. Sources opened

| id (`library/papers/`) | link | use | PDF pages |
| --- | --- | --- | --- |
| `fisher22` | http://hdl.handle.net/2440/15172 (local copy is a JSTOR scan from https://lies.mat.uc.cl/wp-content/uploads/2020/12/Fisher1922.pdf) | original: likelihood, method, figure | 15-20 |
| `stigler-mle` | https://arxiv.org/pdf/0804.2996 | history, counterexamples | 1-9, 13-18 (search on 10-13) |
| `geyer-mle` | https://arxiv.org/pdf/1206.4762 | conditions, uniform law, proof | 1-2, 19-24 |
| `stats311` (Duchi) | https://web.stanford.edu/class/stats311/lecture-notes.pdf | information, KL, bound, heuristic normality | 379-384, 393-400 |
| `pml-book` (Murphy, textbook) | https://probml.github.io/pml-book/book1.html | standard account, intervals | 137-143, 185-191 |
| `bishop-web` (textbook) | https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf | Gaussian, bias, mixtures, figures | 46-48, 454 |
| `understanding-...` (SSBD, textbook) | https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf | densities, ERM view | 343-346 |
| `freedman06` | https://www.stat.berkeley.edu/~census/mlesan.pdf | sandwich, its limits, Huber paraphrase | 1-8 |
| `buja-models` | https://arxiv.org/pdf/1404.1578 | misspecified regression, data, figure | 1-6, 9-10, 14-17 |
| `efron75` | https://www.jstor.org/stable/2285453 | relative efficiency | 2-3 |
| `kunstner-fisher` | https://arxiv.org/pdf/1905.12558 | natural gradient, empirical Fisher | 1-9 |

Fetched for this pack: the Fisher scan, Freedman, and the arXiv abstract pages (for licences). The Adelaide handle for Fisher came from a search result and was not opened. Other links are the usual public addresses and were not fetched.

## 15. Not opened or not verified

- Huber 1967 and White 1982: no usable copy. Theorem 2 has its own proof here; credit them through Freedman and Buja.
- Aldrich 1997, *R. A. Fisher and the making of maximum likelihood*: the download returns a web page (the old `library/papers/aldrich-fisher/paper.pdf` is also an error page). History rests on Stigler and Fisher 1922.
- Cramér 1946, Rao 1945, Wald 1949, Doob, Hotelling 1930, Neyman-Scott 1948, Le Cam 1953, Amari 1998, Ferguson 1996: cited through the sources named. No priority claim for Cramér or Rao beyond the conventional name.
- Van der Vaart and Lehmann-Casella were not opened. Hájek's original statement and regularity condition were checked directly in section 8.
- Likelihood ratio tests (in the entry's appendix): no source opened. Omit them or gather one first.
- The uniform law (Ferguson) and the convex convergence lemma are cited, not proved.
- Fisher's 1922 efficiency and sufficiency arguments beyond the pages listed were not checked.
- Check-yourself answers and every "ours" item need the finisher's check.

## Textbook pages from the old plan

PDF pages, as printed by `tools/sources.py page`.

- Shalev-Shwartz and Ben-David, section 24.1, pp. 343-345: likelihood as risk.
- `stats311`, section 16.5.1, p. 398: proof sketch.
