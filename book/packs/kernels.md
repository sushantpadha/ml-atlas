# Source pack: `kernels`

Page numbers are printed journal pages unless marked "PDF p.". "Ours" marks a derivation or example made for this pack: check it, and search for a published version, before presenting it as new (none of them should be presented as new).

## 0. Assignment

- Chapter id `kernels`, tier **full** (3,000+ words; all six depth moves). Title in `src/graph.ts`: "Kernels". Question: "How can a learner compare examples through implicit features?" Gist: "A valid kernel computes an inner product in a feature space without explicitly constructing those features."
- `book/chapter-plans/kernels.md`: "Replace explicit feature expansion with pair comparisons. Kernel-regression uses similarities as weights."
- Graph: needs `dot`, `recipe`. `kernel-regression` needs `kernels`. Graph links: `attention` ("Both start from a table of pairwise scores. Attention gives the two sides different features."), `svm`, `mlp` ("A kernel fixes the features in advance. A network learns them."), `positions` (dot product of two wave rows is a kernel of the offset alone), `linear-attention` (a kernel that is a finite dot product lets you sum the keys first).

### What neighbours already cover

`svm` (just before, approved) already establishes: the margin and its distance theorem; the KKT certificate w = Σ α_i y_i x_i; the dual max Σα − ½ΣΣ α_i α_j y_i y_j x_iᵀx_j; soft margin and hinge loss; that replacing x_iᵀx_j by k(x,x') = φ(x)ᵀφ(x') gives nonlinear boundaries, with example (1+x_iᵀx_j)² and the Cortes-Vapnik quadratic-classifier figure; that a stored Gram matrix takes n² entries and prediction takes one kernel call per nonzero coefficient; history: Vapnik-Chervonenkis margin in the 1960s, Boser-Guyon-Vapnik 1992 kernel substitution, precedent Aizerman et al. 1964, Cortes-Vapnik 1995 soft margin; the Cortes-Vapnik USPS table by polynomial degree. Do not repeat these: build on them. `svm` never says which functions k are allowed, nor proves that any regularised linear fit has the form Σα_i k(x_i,·). Those are this chapter's job.

`kernel-regression` owns Nadaraya-Watson weighting (kernels as *local averaging weights*, need not be positive definite). `attention` section "Attention as local regression" covers attention as kernel smoothing. `linear-attention` owns factorised attention kernels. Link, do not re-derive.

### From the old chapter

Keep section ids: `fold`, `shortcut`, `valid`, `bill`, `attention` (notes and links depend on them; titles may change). `book/exercises/kernels.yaml` anchors a prediction prompt after `shortcut` ("Double x in the worked example. What happens to the kernel value of 25?" → 100, referring to x=(1,2), z=(3,1), (xᵀz)²=25) and recall items on `shortcut` and `bill`. Keeping that worked example keeps the prompt valid. No interactive figure; `checks/kernels.py` asserts the path string of the inline SVG in `fold`, so the finisher must update the check if the SVG goes. No browser test names this chapter.

Useful old examples (verified):
- Days with wind x = −2,−1,0,1,2, labels −1,+1,+1,+1,−1. No single threshold on x separates them; in (x, x²) the line x² = 2.5 does (x = ±1.58).
- Kernel ridge on the same data, k(a,b) = (1+ab)², λ = 0.1 (computed here): α = (−0.759, 2.762, −2.732, 2.762, −0.759); fitted values (−0.924, 0.724, 1.273, 0.724, −0.924); scores at −1.8, 0.5, 3 are −0.507, 1.136, −3.671. In features (1, √2 x, x²) the same fit is w = (1.273, 0, −0.549), so f(x) = 1.273 − 0.549x², zero at x ≈ ±1.52.
- Pair features: x=(1,2) → (1, 2.83, 4); z=(3,1) → (9, 4.24, 1); dot product 25 = (xᵀz)².
- Impossible similarity table [[1,.9,0],[.9,1,.9],[0,.9,1]]: eigenvalues −0.27, 1, 2.27. Geometric reading: unit vectors with dot .9 are 26° apart, so A and C are at most 52° apart, but dot 0 needs 90°.
- 768 inputs give 295,296 squares and pairwise products. 10⁶ examples give 10¹² Gram entries, 4 TB in float32.
Fix from the old review: "may need every training example at prediction time" is true of kernel ridge and GP, while an SVM keeps only the support vectors.

## 1. History and credit

- **1904-1909, integral equations.** Hilbert studied symmetric kernels of integral equations. **Mercer 1909** (Phil. Trans. A 209:415-446, [scan](https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2023/11/Mercer-original-compressed_compressed.pdf)) defined a continuous symmetric k(s,t) on a square to be of *positive type* when ∫∫k(s,t)θ(s)θ(t) ≥ 0 for every continuous θ. He showed (around p. 425) that this forces every finite matrix [k(s_i,s_j)] to be positive semidefinite, and (p. 444) that the eigenfunction series Σψ_n(s)ψ_n(t)/λ_n then converges absolutely and uniformly to k. His λ_n are the reciprocals of today's operator eigenvalues. He was not doing learning. The word "kernel" comes from this use: the k in (T_k f)(x) = ∫k(x,x')f(x')dx' ([Schölkopf, Herbrich and Smola 2001](https://alex.smola.org/papers/2001/SchHerSmo01.pdf), eq. 3).
- **1950, reproducing kernels.** Aronszajn, "Theory of reproducing kernels", Trans. AMS 68:337-404 ([DOI](https://doi.org/10.1090/S0002-9947-1950-0051437-7); **not opened**, the AMS site blocks automated fetches). The theorem that every positive definite kernel on any set has a unique reproducing kernel Hilbert space (RKHS), and conversely, is called Moore-Aronszajn ([Hofmann, Schölkopf and Smola 2008](https://arxiv.org/pdf/math/0701907), section 2.2, PDF p. 6-7). A search summary says Aronszajn credits E. H. Moore (unverified).
- **1964, potential functions.** [Aizerman, Braverman and Rozonoer](https://cs.uwaterloo.ca/~y328yu/classics/kernel.pdf), Automation and Remote Control 25:821-837 (translation; journal pages 821-). This is much more than a mention of the trick:
  - p. 823-825: assume the separating function expands as Ψ(x) = Σ_{i≤N} c_i φ_i(x); define a "potential function" K(x,y) = Σ_{i=1}^∞ λ_i² φ_i(x)φ_i(y) (eq. 1). The name is an analogy with electrostatics ([Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) p. 292).
  - p. 825: the algorithm. Keep a function K_r(x). When the next training point is classified correctly, leave it; when a point of class A is misclassified add K(x, x^{r+1}), of class B subtract it. This is the **kernel perceptron**.
  - p. 826: so K_r(x) = Σ K(x,x^s) − Σ K(x,x^q) over the points that caused errors (eq. 2), and K(x,y) = (z,u) is a scalar product in a "linearization space" with coordinates z_i = λ_i φ_i(x) (eq. 4). The dual expansion, the implicit feature map and the geometry are all there.
  - p. 823-824: they argue one need not know the φ_i; only smoothness ("well expandable") matters. The convergence proof builds on Novikoff's perceptron theorem.
- **1964, a separate line:** Nadaraya and Watson's kernel regression (see `kernel-regression`). Same word, weights for averaging, no feature space needed.
- **1970-1971, splines.** [Kimeldorf and Wahba](https://pages.stat.wisc.edu/~wahba/ftp1/oldie/kw71.pdf), J. Math. Anal. Appl. 33:82-95, used an RKHS to solve spline interpolation and smoothing explicitly. Lemma 5.1 and Theorem 5.1 (p. 90): the minimiser of a quadratic data misfit (Ru−z)ᵀS(Ru−z) + ∫(Lu)² is a finite combination of the representers of the observation functionals plus an unpenalised finite-dimensional part. This is the representer theorem, for quadratic loss. They remark (p. 91) that special cases were announced by Schoenberg (1964) and Greville and Schoenberg (1965). Section 7 (p. 93-94) shows spline smoothing equals minimum-variance prediction of a Gaussian stochastic process, that is, the regression/GP link. Their 1970 Annals paper on the Bayesian correspondence is cited by SHS 2001 (not opened).
- **1975:** Poggio used the identity for (x·y)^p in polynomial approximation ([KPCA paper](https://www.mlpack.org/papers/kpca.pdf), eq. 3.3 text; [Boser et al.](https://web.archive.org/web/20240615035910id_/https://www.svms.org/training/BOGV92.pdf), who cite it for (x·x'+1)^q). Poggio's paper not opened.
- **1992:** Boser, Guyon and Vapnik combine the maximum margin with the kernel expansion (their eq. 5: K(x,x') = Σφ_i(x)φ_i(x'), "under certain conditions"), citing Aizerman et al. They report on digit set DB2 (7,300 train, 2,000 test, 16×16): error 10.5% linear, 5.8%, 5.2%, 4.9%, 5.2% for q = 1..5, with feature dimension from 256 to about 10^12, against 5.1% for a five-layer network. Mean support patterns per classifier 97, 89, 79, 72, 69. (`svm` owns the 1995 table.)
- **1996:** Neal showed that a one-hidden-layer network with a suitable random prior tends to a Gaussian process as width grows (via Bishop section 6.4.7, p. 319-320; Neal's book not opened). Bishop notes the loss: in that limit the outputs become independent, so they no longer share hidden units.
- **1998:** [Schölkopf, Smola and Müller](https://www.mlpack.org/papers/kpca.pdf), Neural Computation 10:1299-1319, kernel PCA. They state that any algorithm using only dot products can be kernelised, that this "was known" but little used outside SVMs, and give the first prominent unsupervised use. Shalev-Shwartz and Ben-David (p. 225) credit them with first stating this generally; Aizerman et al. had applied it to one algorithm.
- **2001:** Schölkopf, Herbrich and Smola generalise the representer theorem (below) and say cost-function generalisations had been stated by Cox and O'Sullivan (1990).
- **2001:** [Williams and Seeger](https://proceedings.neurips.cc/paper/2000/file/19de10adbaa1b2ee13f77f679fa1483a-Paper.pdf) bring the Nyström method to kernel machines (NIPS 13).
- **2007:** [Rahimi and Recht](https://people.eecs.berkeley.edu/~brecht/papers/07.rah.rec.nips.pdf), random features.
- **2018:** [Jacot, Gabriel and Hongler](https://arxiv.org/pdf/1806.07572), neural tangent kernel.

Do not claim: that SVMs invented the kernel trick; that Mercer's theorem is needed for the trick (only positive semidefiniteness is, below); that Kimeldorf-Wahba proved the theorem for arbitrary losses.

## 2. Setup and theory

Symbols: n training examples (x_i, y_i), x in any set X; φ: X → H a feature map into a Hilbert space; K the n×n Gram matrix K_ij = k(x_i,x_j); k_x = (k(x_1,x),…,k(x_n,x))ᵀ; λ ridge penalty; D number of random features; m number of Nyström landmarks. (`book/notation.md` reserves B for batch size and d for width, K also for attention keys, so say which K is meant.)

### 2.1 Validity

**Definition** (SHS 2001 def. 3): k is positive definite if k is symmetric and Σ_ij c_i c_j k(x_i,x_j) ≥ 0 for every finite set of points and real c. (Strictly this is "semidefinite".)

**Theorem** (SSBD Lemma 16.2, p. 221-222; [book](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning)): a symmetric k is an inner product k(x,x') = ⟨φ(x),φ(x')⟩ in some Hilbert space iff it is positive semidefinite.
Proof. (⇒) cᵀKc = ‖Σc_iφ(x_i)‖² ≥ 0. (⇐) Set φ(x) = k(·,x), span these functions, define ⟨Σα_i k(·,x_i), Σβ_j k(·,x'_j)⟩ = Σα_iβ_j k(x_i,x'_j). Then:
1. Well defined: the sum equals Σ_j β_j f(x'_j) and also Σ_i α_i g(x_i), so it does not depend on which expansion represents f or g.
2. Positive semidefinite by assumption.
3. Reproducing property: ⟨k(·,x), f⟩ = f(x).
4. Cauchy-Schwarz holds for any semidefinite form, so |f(x)|² ≤ k(x,x)⟨f,f⟩. Hence ⟨f,f⟩ = 0 forces f = 0, and the form is an inner product.
5. Complete the space. This is the RKHS H_k; it needs no topology on X.
SSBD's printed proof skips steps 1 and 4 (it asserts definiteness from K(x,x) ≥ 0); SHS section 1.2 (p. 418-419) does them properly. Use SHS's version.

**Consequences.** |k(x,x')|² ≤ k(x,x)k(x',x'). |f(x)−f(x')| ≤ ‖f‖·‖φ(x)−φ(x')‖, with ‖φ(x)−φ(x')‖² = k(x,x)−2k(x,x')+k(x',x') (ours, one line from reproducing + Cauchy-Schwarz; this is why the RKHS norm measures smoothness in the kernel's own distance).

**Feature maps are not unique.** (x_1², x_2², x_1x_2, x_2x_1) and (x_1², x_2², √2x_1x_2) give the same (xᵀx')² (KPCA section 3). Any rotation of φ does too. The kernel, not φ, determines predictions.

**Mercer** (Murphy, *Probabilistic ML: An Introduction*, section 17.1.1, PDF p. 598; SSBD 16.5 calls Lemma 16.2 a simplification of Mercer's conditions): for continuous k on a compact domain with a measure, k(x,x') = Σ_m μ_m e_m(x)e_m(x') with μ_m ≥ 0 and e_m orthonormal eigenfunctions of f ↦ ∫k(·,x')f(x')p(x')dx'. So φ_m = √μ_m e_m is one explicit feature map. Eigenvalue decay says how many directions matter.

**Closure** (Bishop eqs. 6.13-6.22, p. 296): for valid k_1, k_2: ck_1 (c>0), f(x)k_1f(x'), q(k_1) for polynomial q with nonnegative coefficients, exp(k_1), k_1+k_2, k_1k_2, k_3(ψ(x),ψ(x')), xᵀAx' with A ⪰ 0 are valid. Sum = concatenated features; product = tensor-product features (Schur product theorem for the matrices).

**Examples.** Here d is the input dimension (as in `svm`) and p a polynomial degree.
- (xᵀz)² = φ(x)ᵀφ(z), φ(x) = (x_1², √2x_1x_2, x_2²) (Bishop eq. 6.12). All degree-p monomials of d inputs: C(d+p−1, p) distinct features, while the kernel costs O(d). 16×16 images, p=5: about 9.5×10⁹ (KPCA paper says 10^10). (1+xᵀz)^p includes all lower degrees (SSBD example 16.1).
- Gaussian exp(−‖x−z‖²/2σ²) = e^{−‖x‖²/2σ²} e^{xᵀz/σ²} e^{−‖z‖²/2σ²}: valid by closure (Bishop eq. 6.25). One dimension, σ=1: features e^{−x²/2}xⁿ/√(n!), n = 0,1,… (SSBD example 16.2). Infinite-dimensional; every point has unit norm, ‖φ(x)−φ(z)‖² = 2−2k(x,z) ≤ 2.
- tanh(a xᵀx' + b) is **not** positive semidefinite in general, though it was used (Bishop eq. 6.37 p. 299; KPCA eq. 3.7).
- Kernels on sets, strings, graphs: 2^{|A∩B|} on subsets (Bishop eq. 6.27), substring counts (SSBD section 16.2.1), Fisher kernel (Bishop p. 298). The input needs no vector form.
- Nonstationary/stationary: stationary kernels depend on x−x' only.
- Attention link: exp(qᵀk) with one shared feature map is valid (exp of a linear kernel); with separate query and key maps the score table is not symmetric, so it is not a Gram matrix of one feature set. Attention only needs positive weights.

### 2.2 Representer theorem (candidate main result)

**Theorem** (SHS 2001, Theorem 1, p. 419-421). Let k be positive definite on X, g: [0,∞) → ℝ strictly increasing, c an arbitrary loss on (x_i, y_i, f(x_i))_{i≤n}, possibly +∞ and coupling the examples. Every minimiser over f ∈ H_k of
  c((x_1,y_1,f(x_1)),…,(x_n,y_n,f(x_n))) + g(‖f‖)
has the form f = Σ_{i=1}^n α_i k(x_i,·).
Proof. Split f = Σα_iφ(x_i) + v with v ⊥ every φ(x_j). By reproducing, f(x_j) = ⟨f, φ(x_j)⟩ does not depend on v, so the loss does not. ‖f‖² = ‖Σα_iφ(x_i)‖² + ‖v‖², so v ≠ 0 strictly raises the penalty. ∎
Conditions to state: existence of a minimiser is not claimed; convexity is not needed for the form, but without it there can be several local minima; if g is only nondecreasing, *some* minimiser has the form (SSBD Theorem 16.1, p. 218, has this version). With an unpenalised part (bias, or fixed functions ψ_p with full-rank design) add Σβ_pψ_p (SHS Theorem 2). The penalty must be an increasing function of the RKHS norm: an ℓ1 penalty on coefficients or an arbitrary norm gets no such guarantee.
Resulting finite problem: min_α c(…, (Kα)_j, …) + g(√(αᵀKα)). Dimension n whatever dim H is.

### 2.3 Solve it: kernel ridge regression

min_w ½‖Φw−y‖² + (λ/2)‖w‖², Φ with rows φ(x_i)ᵀ. Setting the gradient to zero gives w = Φᵀa with a = (K+λI)^{-1}y, and f(x) = k_xᵀ(K+λI)^{-1}y (Bishop eqs. 6.2-6.9, p. 293-294). Primal costs a solve in the feature dimension, dual an n×n solve. Scaling convention: with mean loss (1/n)Σ and λ‖w‖², it becomes (K+λnI)^{-1}y ([Rudi and Rosasco](https://arxiv.org/pdf/1602.04474), eq. 2).
Identity behind it (ours, standard push-through): (ΦᵀΦ+λI)^{-1}Φᵀ = Φᵀ(ΦΦᵀ+λI)^{-1}.

**Spectral solution (ours; standard, the ridge shrinkage of `ridge` in the kernel basis).** K = Σμ_i u_iu_iᵀ (μ_i here are Gram eigenvalues). Fitted values Kα = Σ_i [μ_i/(μ_i+λ)] (u_iᵀy) u_i. Directions with μ_i ≫ λ are fitted, those with μ_i ≪ λ ignored. The kernel's spectrum on the data *is* its prior about which label patterns are easy. ‖f‖² = αᵀKα = Σ μ_i(u_iᵀy)²/(μ_i+λ)², which at λ→0 is Σ(u_iᵀy)²/μ_i = yᵀK^{-1}y: patterns along small-eigenvalue directions cost a large norm.

**Worked example (ours, verified): XOR.** Points (±1,±1), y = x_1x_2, k = (1+xᵀx')². K has 9 on the diagonal and 1 elsewhere = 8I + 11ᵀ; eigenvalues 8 (three times) and 12. y ⊥ 1, so α = y/(8+λ) and, summing Σ_i y_i(1+x_iᵀx)² = 8x_1x_2, f(x) = 8x_1x_2/(8+λ) for every x. No linear function of (x_1,x_2) does better than f=0 on XOR; the kernel fit is the product feature, recovered without writing it, shrunk by 8/(8+λ).

**Width regimes of the Gaussian kernel (ours).** σ → 0: K → I, f(x_i) = y_i/(1+λ) and f(x) → 0 away from data: memorisation, no generalisation. σ → ∞: K → 11ᵀ, f → constant Σy/(n+λ) (at any finite large σ and tiny λ the higher-order terms still matter, so state the limit at fixed λ>0).

**Rival a student proposes first:** (a) build the features explicitly (cost C(d+p−1,p), impossible for Gaussian); (b) score with any similarity s(x,x') that seems sensible. (b) fails when the table is indefinite: then cᵀSc < 0 for some c, "‖w‖²" = αᵀSα is negative, and the objective ½‖Sα−y‖² + (λ/2)αᵀSα can be unbounded below (ours: along an eigenvector with eigenvalue μ the value is ½(tμ−u ᵀy)² + (λ/2)μt² + const, with curvature μ(μ+λ), negative exactly when −λ<μ<0). So for the 3×3 table above (μ = −0.27), λ > 0.27 gives no minimum, and smaller λ gives no penalty meaning.

### 2.4 Second view: Gaussian processes

Prior f ~ GP(0,k): any finite set of values is Gaussian with covariance K. Observe y_i = f(x_i)+ε_i, ε ~ N(0,σ²). Conditioning the joint Gaussian:
 mean m(x) = k_xᵀ(K+σ²I)^{-1}y, latent variance v(x) = k(x,x) − k_xᵀ(K+σ²I)^{-1}k_x
(Bishop eqs. 6.66-6.68, p. 308-309, whose variance is for the noisy target and so adds σ²; Murphy section 17.2.2, PDF p. 605). So the posterior mean **is** kernel ridge with λ = σ². What is new: an error bar, which does not depend on y; and marginal likelihood ln p(y) = −½ln|K+σ²I| − ½yᵀ(K+σ²I)^{-1}y − (n/2)ln 2π (Bishop eq. 6.69, p. 311), which selects width and noise without a validation set and is non-convex in them. Cost O(n³) for the solve. Far from the data under a Gaussian kernel, m → 0 and v → k(x,x): the model reverts to the prior. Same correspondence in splines: Kimeldorf-Wahba section 7. SHS Example 4: the regularised risk is a negative log posterior under the GP prior (MAP). Do not say the GP's sample paths lie in H_k: for infinite-dimensional kernels they almost surely do not (standard fact, **not verified at a source here**; better omit).

### 2.5 Kernel PCA (same trick, no labels)

Centred features: C = (1/n)Σφ(x_i)φ(x_i)ᵀ, Cv = λv. Every v with λ≠0 lies in the span of the φ(x_i), v = Σα_iφ(x_i), which gives nλα = Kα (KPCA eqs. 2.5-2.12, p. 1301-1302). Unit norm of v needs (nλ)(α·α) = 1. Project a new x: Σα_i k(x_i,x). Features cannot be centred explicitly, but the Gram matrix can: K̃ = K − 1_nK − K1_n + 1_nK1_n, 1_n the matrix of all entries 1/n (their appendix B; formula standard, re-derive). Up to n components, more than the input dimension. SHS Example 5 obtains it as a representer-theorem case. Reported: USPS digits with a linear classifier on polynomial kernel-PCA features reached 4.0% test error, matching an SVM; linear SVM on pixels 8.9% (p. 1311).

## 3. Variants: escaping n²

Costs of exact kernel ridge: O(n²) memory, O(n³) time, and O(n) kernel calls per prediction (Rudi-Rosasco p. 3; Rahimi-Recht section 1: O(nd) per test point). Iterative methods avoid the inverse but still touch K.

### 3.1 Nyström

Pick m ≪ n landmark points. K̃ = K_{nm}K_{mm}^{-1}K_{mn} ([Williams and Seeger](https://proceedings.neurips.cc/paper/2000/file/19de10adbaa1b2ee13f77f679fa1483a-Paper.pdf), eq. 10, PDF p. 3). Exact on the landmark block; the error on the rest is the Schur complement K_{(n−m)(n−m)} − K_{(n−m)m}K_{mm}^{-1}K_{m(n−m)}; exact if rank K = m and the landmarks are independent. With Woodbury, GP regression costs O(m²n) (eq. 11). Geometric reading (ours): it projects every φ(x) onto the span of the m landmark features; equivalently explicit features z(x) = K_{mm}^{-1/2}k_m(x).
Evidence (Table 1, PDF p. 6; USPS "4 versus rest", 7,291 train, 2,007 test, Gaussian kernel, mean errors over 10 random subsets): full GP 36 errors. m = 1024, 512, 256, 128, 64: Nyström 35.9, 34.7, 34.5, 46.8, 101.3; GP trained on only those m points 54.1, 64.6, 77.2, 102.9, 127.4. So m=256 matches the full model, m=64 fails, and using all labels beats discarding them.

### 3.2 Random Fourier features

**Bochner** (Rahimi-Recht Theorem 1): a continuous shift-invariant k(x−y) is positive definite iff it is the Fourier transform of a nonnegative measure. If k(0)=1 that measure is a probability p(ω). Then k(x−y) = E_ω[cos ωᵀ(x−y)], and with b uniform on [0,2π], z_ω(x) = √2 cos(ωᵀx+b) satisfies E[z_ω(x)z_ω(y)] = k(x−y) (the second cosine, in x+y+2b, averages to zero). Stack D of them with factor 1/√D. Gaussian e^{−‖Δ‖²/2}: ω ~ N(0,I). Laplacian e^{−‖Δ‖₁}: independent Cauchy coordinates. Prediction drops from O(nd) to O(Dd) per point after training a linear model (dense ω; the paper says O(D+d)) (ridge costs O(nD²+D³)).
**Error at one pair.** z_ω(x)z_ω(y) ∈ [−2,2], so Hoeffding gives Pr[|z(x)ᵀz(y)−k| ≥ ε] ≤ 2 exp(−Dε²/8). **The paper's section 3 prints /4; its own appendix (eq. 6) uses /8, and /8 is what Hoeffding gives.** Variance (ours): Var[z_ω(x)z_ω(y)] = 1 + k(2Δ)/2 − k(Δ)², so the root-mean-square error is √(Var/D): order 1/√D.
**Uniformly** over a compact set M of diameter diam(M): Pr[sup|…| ≥ ε] ≤ 2⁸(σ_p diam(M)/ε)² exp(−Dε²/(4(d+2))), σ_p² = E‖ω‖², so D = Ω((d/ε²)log(σ_p diam(M)/ε)) (Claim 1, as printed; the constant depends on the appendix, do not rely on it).
**Kernel error is not prediction error.** [Rudi and Rosasco](https://arxiv.org/pdf/1602.04474) Theorem 1: for ridge regression with random features, assuming bounded features and labels, a minimiser in H_k, λ = n^{-1/2} and n large enough, D of order √n log n features give excess risk of order n^{-1/2}, the same rate as exact kernel ridge. Earlier bounds had required order n.
**Paper's experiments** (Table 1): ridge on random features against exact or approximate SVMs, e.g. Adult (32,000): Fourier D=500 14.9% error in 9 s vs exact SVMlight 15.1% in 7 min. Forest Cover (522,000): Fourier D=5000 11.6%, their second method (random binning) 2.2%, libSVM 2.2% in 44 h vs 25 min. So smooth Fourier features fail where the boundary is very rough. Timings are from different codes and 2007 hardware.

| | Nyström | Random Fourier features |
| --- | --- | --- |
| Basis | m training points (data dependent) | D random waves (data independent) |
| Kernels | any positive definite | shift-invariant |
| Per input | m kernel calls, then m×m map | D projections and cosines |
| Error | [Yang et al. 2012](https://proceedings.neurips.cc/paper/2012/file/621bf66ddb7c962aa0d22ac97d69b793-Paper.pdf): generalisation bounds of order m^{-1/2} for both in general; Nyström improves to order 1/m when the Gram spectrum has a large gap | |

## 4. Where local kernels fail

**Rates.** For a Gaussian-type kernel regression estimator, error ≈ C_1/(nσ^d) + C_2σ⁴, optimised at σ ∝ n^{-1/(4+d)}, giving n^{-4/(4+d)}: examples needed grow exponentially in input dimension d. If data lie on a lower-dimensional manifold, that dimension is what counts ([Bengio, Delalleau and Le Roux 2005](https://proceedings.neurips.cc/paper/2005/file/663772ea088360f95bac3dc7ffb841be-Paper.pdf), section 1, quoting Härdle et al.).
**Variations, not dimension.** Theorem 2.1 (from Schmitt 2002): a 1-D Gaussian kernel machine with k centres has at most 2k zeros. Corollary 2.2: if the target changes sign 2k times along a line, at least k centres are needed.
**Parity** (Theorem 2.4): for Gaussians of one width **centred on points of {0,1}^d**, with a bias, solving d-bit parity needs at least 2^{d−1} nonzero coefficients. Condition matters: with free centres d+1 Gaussians suffice (their remark, p. after Theorem 2.4). So the limit is of the data-centred expansion that the representer theorem forces, not of Gaussians. The paper's claim: local smoothness is not enough; functions with short descriptions can have exponentially many variations.

## 5. Kernels and neural networks

### 5.1 Neural tangent kernel

Linearise f(x;θ) ≈ f(x;θ_0) + ∇_θf(x;θ_0)ᵀ(θ−θ_0): a linear model on features φ(x) = ∇_θf(x;θ_0), kernel Θ(x,x') = ∇f(x)ᵀ∇f(x'). Under gradient flow on any loss, df(x)/dt = −Σ_i Θ_t(x,x_i) ∂L/∂f(x_i) (ours, chain rule; Jacot section 4). Exact for any network; the difficulty is that Θ_t moves.
**Theorem** ([Jacot et al.](https://arxiv.org/pdf/1806.07572) Theorems 1-2). Fully connected network in the *NTK parameterisation* (pre-activation = W a/√n_ℓ + βb, weights N(0,1)), Lipschitz twice-differentiable σ with bounded second derivative, hidden widths → ∞: Θ converges in probability to a deterministic kernel at initialisation, given recursively, and stays constant during training (over any [0,T] with bounded integrated training direction). Recursion: Σ^(1) = xᵀx'/n_0 + β²; Σ^(L+1) = E[σ(f(x))σ(f(x'))] + β² with f ~ GP(0,Σ^(L)); Σ̇ the same with σ′; Θ^(1) = Σ^(1); Θ^(L+1) = Θ^(L)Σ̇^(L+1) + Σ^(L+1). Σ is the Gaussian-process kernel of the untrained network (last layer only); Θ adds the learning of lower layers. ReLU is not twice differentiable, though their experiments use it.
**Consequence** (section 5): squared loss gives f_t = f* + e^{−tΠ}(f_0 − f*) on the training set; each kernel principal component decays as e^{−tλ_i} (motivating early stopping); if the limit Gram matrix is positive definite (proved for data on the sphere, non-polynomial σ, depth ≥ 2), at t→∞ f(x) = κ_xᵀK^{-1}y + (f_0(x) − κ_xᵀK^{-1}y_0). The mean term is ridgeless kernel regression; the second is a Gaussian term from initialisation.

### 5.2 Lazy training: the linear regime comes from scale

[Chizat, Oyallon and Bach](https://arxiv.org/pdf/1812.07956) (NeurIPS 2019): multiplying the model output by a large α (output zero at initialisation, loss divided by α²) makes the model behave as its linearisation, for essentially any parametric model; width is one way to get it. CIFAR-10, VGG-11 (section 3, p. 8, Fig. 3): as α grows from 1 the test accuracy falls from about 89% to a plateau near 55% (read from plot). Widened and fully linearised: VGG-11 61.7% test (61.0% train), ResNet-18 56.7% (55.0%), against standard 89.7% and 91.0%. Caveats they state: poorly conditioned linearised model (low *training* accuracy), no batch norm in the first experiment, and they do not claim wide networks are not lazy under standard initialisation.

### 5.3 How good can the kernels be? (evidence on both sides)

- [Arora et al. 2019](https://arxiv.org/pdf/1904.11955) Table 1, CIFAR-10, no augmentation or batch norm: depth 11 vanilla CNN 69.48% vs its exact convolutional NTK 65.90%; with global average pooling CNN 82.92% vs CNTK 77.43% (depth 21: 75.57/64.09 and 83.30/77.08). The kernel trails the finite net by about 6 points in the pooled case, and at depth 3 the kernel *beats* it (70.47 vs 63.81).
- [Shankar et al. 2020](https://arxiv.org/pdf/2003.02237): a hand-composed kernel reaches 90% on CIFAR-10 against 96% for the corresponding network (abstract); on small datasets their compositional kernels beat NTKs, and networks beat both.
- [Lee et al. 2020](https://arxiv.org/pdf/2007.15801) abstract: infinite-width kernels outperform fully connected finite networks, underperform convolutional finite networks; the untrained-network (NNGP) kernel frequently beats the NTK.
- [Fort et al. 2020](https://arxiv.org/pdf/2010.15110): in standard training the tangent kernel changes rapidly in the first 2-3 epochs, and the kernel after 3-4 epochs performs 3 times better than the initial one (their "outperform by a factor of 3", abstract).
- [Belkin, Ma and Mandal 2018](https://arxiv.org/pdf/1802.01396): kernel classifiers fit to zero training error still test well, even with added label noise, and Laplacian kernels fit random labels. So interpolation and good generalisation are not special to deep networks.

### 5.4 What a fixed kernel cannot do

- [Ghorbani et al. 2020](https://arxiv.org/pdf/2006.13409): with nearly isotropic inputs, RKHS methods suffer the curse of dimensionality when the target depends on a few directions, and networks can learn those directions. When inputs share the target's low-dimensional structure (images: low frequencies) the gap closes. Test: add high-frequency noise to Fashion-MNIST (Fig. 1): all methods start near 0.91-0.92; at noise strength 3 the network is about 0.85 and the NTK kernel ridge about 0.82 (read from plot).
- [Allen-Zhu and Li 2019](https://arxiv.org/pdf/1905.10337) (abstract): there are functions that a three-layer residual network learns efficiently and for which every kernel method, NTK included, has much larger test error at the same sample size. A theorem about specific constructed classes.
- [Yang and Hu 2021](https://arxiv.org/pdf/2011.14522): in their class of parameterisations, a network's infinite-width limit either learns features or is kernel gradient descent, never both; NTK parameterisation gives the second, so last-layer features after pretraining are essentially those of initialisation. Other parameterisations (their maximal-update one) keep feature learning at infinite width. So "wide networks are kernels" is a statement about a parameterisation.

## 6. Limits and open questions (material)

- The kernel is chosen before the labels are seen (except hyperparameters, e.g. by marginal likelihood, or multiple-kernel learning, not researched here).
- n² memory, n³ time; approximations trade this for m or D.
- Kernel values are not probabilities; validity says nothing about usefulness (any valid kernel may be badly matched to the task).
- Open: a predictive theory of which features finite networks learn; why some engineered kernels do so well on images.

## 7. Check-yourself ideas

- Replace ‖f‖² by an ℓ1 penalty on w in feature space: does the representer theorem still hold? (No: orthogonal decomposition uses the Hilbert norm.)
- Change λ in the XOR example, or use k = xᵀx' on it (K has y in its null space: f = 0).
- Double the data by duplicating every point in kernel ridge (summed loss): how must λ change? (Double it.)
- Is k(x,x') − 1 valid if k is? (Not in general.) Is min(x,x') on positive integers? (Yes, SSBD exercise 16.4: it counts shared indicator features.)
- A wide network in NTK parameterisation is pretrained, then a linear probe is compared with one on a random network: what does Yang-Hu predict?

## 8. Figures

All in `public/figures/kernels/`, cropped from the papers, viewed at ≤390 px. Licences: not checked; record URL and "licence unchecked" in `book/reviews/kernels.md`.

1. `kernel-pca.webp` — eight contour panels, three clusters, Gaussian kernel. Panels rearranged by us into 2 columns, reading left to right. Caption: "The first eight kernel principal components of three point clouds, in reading order. The first two tell the clusters apart and later ones split each cluster. A plane has only two linear components. Schölkopf, Smola and Müller, [Nonlinear component analysis as a kernel eigenvalue problem](https://www.mlpack.org/papers/kpca.pdf), fig. 4, p. 1311, panels rearranged." Kernel: exp(−‖x−y‖²/0.1).
2. `random-fourier.webp` — points projected on a random direction ω, then wrapped onto a circle. Caption: "One random feature: project on a random direction, then wrap the line around a circle. Rahimi and Recht, [Random features for large-scale kernel machines](https://people.eecs.berkeley.edu/~brecht/papers/07.rah.rec.nips.pdf), fig. 1, p. 3 (diagram only)." The diagram labels input space R^D; it is the input dimension d, not the feature count D.
3. `ntk-functions.webp` — trained networks of width 50 and 1000 against the infinite-width Gaussian distribution's 10th, 50th, 90th percentiles, four training points. Caption: "Trained networks (dotted) scatter much as the infinite-width theory (blue) predicts. Jacot, Gabriel and Hongler, [Neural tangent kernel](https://arxiv.org/pdf/1806.07572), fig. 2, p. 8." Depth 4, ReLU, inputs on the unit circle.
4. `lazy-scale.webp` — CIFAR-10 train/test accuracy and activation stability against output scale α (VGG-11). Caption: "As the output scale α pushes training into the linear regime, activations stop switching and accuracy falls. Chizat, Oyallon and Bach, [On lazy training in differentiable programming](https://arxiv.org/pdf/1812.07956), fig. 3a, p. 9."
5. `noise-kernel-network.webp` — accuracy against high-frequency noise on Fashion-MNIST for linear, quadratic, network (NN), random-feature and tangent-kernel ridge (KRR) and SGD-trained linearisations (RF, NT). Caption: "Kernel methods match the network on clean images and fall behind it as noise makes the inputs more isotropic. Ghorbani et al., [When do neural networks outperform kernel methods?](https://arxiv.org/pdf/2006.13409), fig. 1 (left), p. 5."
6. `ntk-embeddings.webp` — PCA of word2vec embeddings of US cities and states: NTK, width 64, infinite-width feature learning. Small legend, orange cities and blue states. Caption: "In the tangent-kernel limit the embeddings stay essentially random; a feature-learning limit separates cities from states. Yang and Hu, [Feature learning in infinite-width neural networks](https://arxiv.org/pdf/2011.14522), fig. 1, p. 1."

Suggested priority: 1, 4, 5, 3; then 2, 6.

## 9. Source ids for `book/sources.json`

Existing: `bishop`, `randomfeatures` (its URL is the NeurIPS copy). New ones need ids for: SHS 2001, Aizerman 1964, Mercer 1909, Kimeldorf-Wahba 1971, KPCA 1998, Boser 1992 (check whether present), Williams-Seeger, Bengio et al. 2005, Jacot, Chizat, Arora, Lee, Ghorbani, Yang-Hu, SSBD, Murphy, Rudi-Rosasco. PDFs are under `library/papers/<folder>/`: aizerman64, mercer09, kimeldorf71, shs01, kpca, rahimi07, nystrom01, bengio-curse, ntk, arora-cntk, chizat-lazy, lee-finite, ghorbani-outperform, yang-hu, fort-kernel, shankar-kernels, hofmann08, rudi-rosasco, yang-nystrom, belkin18, allenzhu-li, boser92.

## 10. Not opened or not verified

- Aronszajn 1950 (site blocks fetches); Moore's priority.
- Kimeldorf-Wahba 1970; Poggio 1975; Neal 1996; Schmitt 2002; Cox-O'Sullivan 1990; Rasmussen-Williams.
- Allen-Zhu-Li, Lee, Shankar, Fort, Belkin, Yang et al.: abstracts and introductions only; proofs unread.
- Mercer: theorem statement and definition read; his proof unread.
- Plot readings are approximate and marked. The Nyström table was read from a rendered page (the PDF text is garbled).
- Positive-semidefinite examples beyond those cited, and GP sample paths lying outside H_k, are unverified.
