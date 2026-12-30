# Source pack: `linear` (linear regression)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard, and have the finisher check it. Page numbers are printed pages unless marked "PDF p.". All PDFs are under `library/papers/<folder>/`; folders are named in section 11.

## 0. Assignment

- Tier **full** (3,000+ words, all six depth moves of STYLE.md). `src/graph.ts`: title "Linear regression", question "How do we predict a continuous target from measured features?", idea "Fit a weighted sum of features by minimizing squared prediction error."
- Needs `recipe`, `matmul`, `variance`. `ridge`, `lasso`, `logistic`, `svm`, `mlp` need `linear`. Links: `projections` ("The fitted values are the shadow of the targets on the sheet spanned by the features."), `interpretability` ("A linear probe is this model fitted on frozen network features."), `pca` ("Regression measures misses along the target and PCA at a right angle.").
- `book/chapter-plans/linear.md` has no entry.

### The one question

**When no weights satisfy all the equations Xw = y, which weights should we pick, and what are they worth?**

### Order of ideas (each answers the question the last one raised)

1. History: more observations than unknowns. Which combination should be believed? Least squares, Legendre and Gauss.
2. Setup, then the main result: the whole set of least-squares solutions, by projection. Raises: why squares?
3. Squares from a noise model: Gaussian maximum likelihood. Raises: what if noise is not Gaussian? Gauss-Markov. Raises: what if the mean is not linear either?
4. Best linear predictor: what least squares estimates when the model is wrong. Raises: how do we compute it, and how precisely?
5. Collinearity and conditioning; normal equations against QR and SVD. Raises: without factorising?
6. Gradient descent: what it converges to, how fast, and what it picks among many solutions.
7. Then what happens with more weights than examples? Minimum-norm interpolation, double descent, ridge.
8. What one example can do: leverage and outliers.
9. What a coefficient means, and why it is not a causal effect.
10. Limits, open questions, check yourself.

History should carry the opening (Galton can sit in it or beside item 4, since regression to the mean is the best linear predictor).

### Neighbours own these: give the result needed, then link

| Chapter | Owns |
| --- | --- |
| `ridge` (standard, written) | penalty, shrink factor s_j²/(s_j²+λ) per singular direction, two-surveyors collinearity example, Gaussian-prior reading, weight decay |
| `lasso` | ℓ1 penalty, soft threshold, sparsity, reading a selected list |
| `bias-variance-tradeoff` (written) | the split; average variance σ²d/B over the training inputs (depth-sounding example) |
| `double-descent` (short, written) | random cosine features figure (40 examples, 10 inputs), the peak at p = 40, ridge removing it, neural network story |
| `logistic`, `softmax` | non-Gaussian targets; the log loss; same gradient form (p − y)x |
| `kernels`, `kernel-regression` | nonlinear features through inner products; local averaging |
| `recipe` | model, loss, optimiser; what squared and absolute loss each predict (mean against median) |
| `gradients`, `sgd`, `mle` | gradient definition, stochastic steps, maximum likelihood in general |
| `pca` | orthogonal distances instead of vertical ones |
| `svm` | margins |
| `generalisation` | held-out data |
| `interpretability` | what a linear probe does and does not show |

`projections`, `least-squares`, `svd`, `mle`, `sgd`, `variance` had no `.mdx` file when this was written: the chapter must be readable without them.

`ridge` and `lasso` open from this chapter, so do not teach penalties here beyond ridge as the limit that defines the minimum-norm solution and as the fix in item 7.

### From the old chapter

- Keep section ids: `line`, `right-angle`, `meaning`, `two-ways`, `everywhere` (titles may change; notes and links depend on ids). `book/exercises/linear.yaml` anchors a prediction prompt after `right-angle`: "The crossing with 2 wagons is measured again and takes 9 minutes instead of 6. Predict the new line..." answer "0 plus 4 per wagon". Recall items point at `right-angle` (normal equations) and `meaning` (weight holds other features fixed). So keep the ferry example where `right-angle` follows it.
- Ferry data: wagons 0,1,2; waits 1,2,6 minutes. Fit 0.5 + 2.5·wagons; residuals 0.5, −1, 0.5; squared sum 1.5; prediction at 3 is 8. XᵀX = [[3,3],[3,5]], Xᵀy = (9,14). Without offset slope 2.8, squared sum 1.8. Wagons in dozens: slope ×12.
- Stops example: km 1,2,3,4; stops 0,1,1,2; times 2,7,9,14 = 2·km + 3·stops. Distance alone gives slope 3.8.
- The old inline SVG (the line and its three misses, in `line`) is worth keeping. `checks/linear.py` asserts its y coordinates appear in the mdx (`190 − 20·minutes`: 180, 130, 40, 30, 170, 150, 70), so the finisher must update the check if it goes.
- Extra ferry numbers (ours, computed): leverages 5/6, 1/3, 5/6 (sum 2); leave-one-out residuals 3, −1.5, 3; eigenvalues of XᵀX 0.838, 7.162; κ(X) = 2.92.
- Drop or fix from the old text: "A gradient step costs about 2Bd" is fine; "points ten times further count a hundred times more" needs the leverage half (section 8).

### Notation

`book/notation.md`: B examples, d width. Use X ∈ R^{B×d} with rows x_bᵀ (a column of ones is one of the d), y ∈ R^B, w ∈ R^d, residual r = y − Xw, noise ε with variance σ², X⁺ pseudoinverse, P = XX⁺ the projection ("hat matrix"), h_b = P_bb leverage, s_1 ≥ s_2 ≥ … singular values, κ = s_max/s_min, λ ridge penalty, η step size, γ = d/B (Hastie's p/n). Define each at first use.

## 1. History and credit

- **The problem.** Astronomy and geodesy gave more linear equations than unknowns, with errors. Earlier rules: Mayer's method added or subtracted groups of equations; Boscovich (1750s) and Laplace minimised the sum of absolute errors with residuals summing to zero ([Stigler 1981](https://doi.org/10.1214/aos/1176345451), p. 470-471; Gauss, *Theoria motus* art. 186, names Boscovich and Laplace).
- **1805, Legendre, first publication.** Appendix "Sur la Méthode des moindres quarrés" to *Nouvelles méthodes pour la détermination des orbites des comètes* ([scan](https://www.york.ac.uk/depts/maths/histstat/legendre2.pdf), pp. 72-75; [English translation](https://www.york.ac.uk/depts/maths/histstat/legendre.htm) by Ruger and Walker). (The scanned title page says 1806, a reissue; the book is dated 1805, appendix 6 March 1805 per secondary sources.) He writes equations E = a + bx + cy + fz + …, makes the sum of squared E a minimum, and derives one equation per unknown (the normal equations). His reasons (p. 72-73), paraphrased: no principle is more general, more exact or easier to apply; it sets up a kind of equilibrium among the errors that keeps extremes from prevailing. He notes the arithmetic mean and the centre of gravity are special cases, and suggests rejecting equations whose errors are too large and subtracting their products from the sums. No probability appears. His application (p. 76-80): the flattening of the Earth from the French meridian arc, getting 1/148.
- **1809, Gauss** (*Theoria motus*; [Davis translation 1857](https://archive.org/details/theoryofmotionof00gausuoft), arts. 175-186, pp. 253-270). Argument of arts. 177-179: take independent errors with density φ and pick unknowns of maximum posterior probability (uniform prior); postulate that for repeated direct measurements the arithmetic mean is the most probable value; this forces φ'(Δ)/Δ constant, so φ(Δ) = (h/√π) e^{−h²Δ²} (the Gaussian; he uses Laplace's integral for the constant). Then maximising probability means minimising the sum of squares, with weights h_i² for unequal precision (art. 179). Art. 180 treats linear equations and when they are indeterminate. Art. 186: squares are chosen over other even powers because they are simplest, "Our principle, which we have made use of since the year 1795, has lately been published by Legendre". He observes that least absolute deviations fits as many equations exactly as there are unknowns (except degenerate cases).
- **Priority.** [Stigler 1981](https://doi.org/10.1214/aos/1176345451): Legendre published in 1805; the American Robert Adrain published in late 1808 or early 1809 (possibly after seeing Legendre); Gauss in 1809. Gauss's claim rests on his word, a cryptic 1798 diary entry, later testimony, and a 1799 letter mentioning "meine Methode". Stigler could not reproduce Gauss's 1799 meridian numbers by least squares on the usual first-order formula (he got 1/158 against Gauss's 1/187), found a second-order version that comes close, and concludes Gauss *probably* had the method between 1794 and 1799, argued "though not conclusively", but failed to communicate it; "it was Legendre who crystalized the idea" (p. 471-472). German astronomers writing in 1806-1807 credit only Legendre (p. 466-467). State it as: published first by Legendre; Gauss very likely used it earlier; Gauss added the probability model.
- **1810-1812, Laplace** justified the Gaussian through the central limit theorem and showed least squares has the smallest variance in large samples ([Hansen 2022](https://users.ssc.wisc.edu/~bhansen/papers/gauss.pdf) p. 7; Laplace not opened).
- **1821-1823, Gauss, *Theoria combinationis*:** dropped normality; optimality from first and second moments only (Hansen p. 7; original not opened). **1912, Markov:** textbook treatment, unbiasedness made explicit (same page; not opened). **1935, Aitken:** correlated noise, generalised least squares (same page; not opened). The name "Gauss-Markov" therefore gives Markov more than he originated; say only what Hansen says.
- **1885-1886, Galton, "regression".** [Regression towards mediocrity in hereditary stature](https://galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf), J. Anthropological Institute 15:246-263. First seen in sweet-pea seed sizes (lecture of 1877; p. 246, and p. 259: each unit of parent diameter gave about one third of a unit in the offspring). Human data: 928 adult children of 205 "mid-parents" (the text says 930; Table I totals 928); female heights multiplied by 1.08. "the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage" (p. 252); level of "mediocrity" 68¼ inches. **The key subtlety** (p. 253-254): reading the same table the other way, the most probable mid-parent deviate of a son is only one third of the son's deviate, not 3/2 of it. So regression is not a force pulling generations together, and the two regression lines differ. Galton asked the mathematician J. D. Hamilton Dickson to derive the elliptical contours of the table (p. 255). His biological reading (ancestral contributions, pp. 252-253, 261) is not what we now mean.
- **1897-1907, Yule** tied Galton and Pearson's "regression" to least squares and gave the general meaning of a coefficient through the partial regression theorem (1907) ([Corielli 2025](https://arxiv.org/pdf/2509.19123), abstract and introduction, a secondary source; Yule not opened). [Aldrich 2005](https://doi.org/10.1214/088342305000000331) (abstract seen only) says Fisher in 1922 merged the Pearson-Yule regression theory with Gauss's least squares into the modern regression model.
- **1933, Frisch and Waugh; 1963, Lovell:** the partialling-out theorem (section 9). Not opened.

Do not claim: that Gauss "invented" it without the dispute; that Gauss derived squares from the central limit theorem (he derived the Gaussian from the mean postulate in 1809); that Galton invented least squares regression.

## 2. Main result: every least-squares solution

**Theorem (candidate for the chapter's main result).** Let X ∈ R^{B×d} of any rank and y ∈ R^B. Let P be the orthogonal projection onto col(X).
(a) w minimises ‖Xw − y‖² iff Xw = Py, iff **XᵀXw = Xᵀy** (normal equations).
(b) The minimum is ‖(I − P)y‖², attained and unique in fitted values even when w is not.
(c) The minimisers are w = X⁺y + z with Xz = 0. X⁺y is the one of smallest norm. It is unique iff rank X = d (needs d ≤ B), and then w = (XᵀX)⁻¹Xᵀy.

**Proof (standard; this ordering ours).** Xw − Py lies in col(X) and (I − P)y is orthogonal to it, so
‖Xw − y‖² = ‖Xw − Py‖² + ‖(I − P)y‖².   (1)
The second term has no w; the first can be zero because Py ∈ col(X). That gives (a) first half and (b). Xw = Py iff y − Xw ⊥ col(X) iff Xᵀ(y − Xw) = 0. Two solutions differ by z ∈ null(X). X⁺y lies in the row space of X, which is orthogonal to null(X), so ‖X⁺y + z‖² = ‖X⁺y‖² + ‖z‖². Existence of a solution never needs XᵀX invertible: Xᵀy is always in the range of XᵀX ([Shalev-Shwartz and Ben-David](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning), section 9.2.1, p. 123-125, do this with the eigendecomposition and pseudoinverse).

**Meaning.** Training error is the part of y the columns cannot reach. The residual is orthogonal to every feature, so with an intercept it sums to zero. Predictions depend only on col(X): rescaling or re-mixing columns by any invertible matrix changes w and not ŷ. Unidentified directions are exactly null(X).

**SVD form.** X = Σ_j s_j u_j v_jᵀ over s_j > 0: X⁺y = Σ_j (u_jᵀy / s_j) v_j, Py = Σ_j (u_jᵀy) u_j.   (2)
Division by s_j is the source of every instability below.

**Calculus route** (old chapter): ∇ of (1/B)‖Xw − y‖² = (2/B)Xᵀ(Xw − y); Hessian (2/B)XᵀX ⪰ 0, so convex and stationary points are global minima. Positive definite iff full column rank ([Murphy, *Probabilistic ML: An Introduction*](https://probml.github.io/pml-book/book1.html), section 11.2.2.1, p. 372-373).

Geometry figure and notation map: [Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) section 3.1.2 (p. 143): targets t ↔ our y, columns φ_j of Φ ↔ our columns of X, fitted y ↔ our Py.

## 3. Why squares

### 3.1 Gaussian maximum likelihood
If y_b = x_bᵀw + ε_b with ε_b independent N(0, σ²), the negative log likelihood is (1/2σ²)‖y − Xw‖² + (B/2) log(2πσ²) (Murphy eq. 11.4-11.5, p. 372; Bishop section 3.1.1, from p. 140). So the MLE of w is least squares for every σ, and then σ̂² = ‖r‖²/B (biased; ‖r‖²/(B − d) is unbiased for full rank, since E‖(I−P)ε‖² = σ² tr(I − P) = σ²(B − d), ours/standard). Other noise gives other losses: Laplace noise gives absolute error (standard). The argument says squares are right *if* the noise is Gaussian with constant variance. Gauss ran it backwards, from the mean to the density.

### 3.2 Gauss-Markov
**Assumptions, all of them:** y = Xw* + ε; X fixed (or condition on it) with full column rank; E[ε] = 0; Cov(ε) = σ²I (equal variances, uncorrelated; independence and normality are **not** needed). **Claim:** among estimators linear in y and unbiased for every w*, ŵ = (XᵀX)⁻¹Xᵀy has the smallest covariance matrix, σ²(XᵀX)⁻¹, in the positive semidefinite order.
**Proof (standard).** Write another linear estimator as Ay, A = (XᵀX)⁻¹Xᵀ + D. Unbiasedness for all w* means AX = I, so DX = 0. Then Cov(Ay) = σ²AAᵀ = σ²[(XᵀX)⁻¹ + DDᵀ], the cross terms vanishing by DX = 0. So every linear combination aᵀŵ has minimal variance.
**What it does not say.** Nothing about biased estimators: ridge can have lower mean squared error (see `ridge`). Nothing when variances differ (then weight by Σ⁻¹: Aitken; Hansen Theorem 3, p. 6). Nothing when the mean is not linear. With Gaussian noise, ŵ is best among *all* unbiased estimators (Cramér-Rao; Hansen Theorem 2, p. 6).
**A 2022 dispute worth two sentences.** [Hansen, "A modern Gauss-Markov theorem"](https://users.ssc.wisc.edu/~bhansen/papers/gauss.pdf) (Econometrica 2022; the PDF read is the Dec 2021 revision) claims "linear" can be dropped: among all estimators unbiased over all distributions with linear mean and finite variance, none beats least squares (Theorem 5, p. 8). [Portnoy 2022](https://doi.org/10.1080/00031305.2022.2076743) (Theorem 1) shows that unbiasedness over such a rich family forces the estimator to be linear; [Pötscher and Preinerstorfer](https://arxiv.org/pdf/2203.01425) argue the same, that the theorems therefore add nothing to the classical ones and warn against dropping the word. Hansen himself notes nonlinear unbiased estimators are a narrow class (p. 4). Safe wording: the theorem is true, and unbiasedness over that family is already a form of linearity.

### 3.3 How far to trust a weight
Under the Gauss-Markov assumptions ŵ = w* + (XᵀX)⁻¹Xᵀε: unbiased, covariance σ²(XᵀX)⁻¹ = σ² Σ_j v_j v_jᵀ / s_j². One feature with intercept: Var(slope) = σ²/Σ(x_b − x̄)². Coefficient j in general: Var(ŵ_j) = σ² / ‖x_j residualised on the other columns‖² (from section 9's theorem), which equals the no-collinearity value times VIF_j = 1/(1 − R²_j), R²_j from regressing column j on the others ([ISLP](https://www.statlearning.com/), section 3.3.3, p. 108; rule of thumb there: VIF above 5 or 10 is a problem). Two standardised features with correlation ρ: VIF = 1/(1 − ρ²): 5.3 at ρ = 0.9, 50 at ρ = 0.99 (ours).

## 4. When the model is wrong

Let (x, y) be drawn from any distribution with finite second moments, Σ = E[xxᵀ] invertible, μ(x) = E[y|x]. Define w* = argmin E(y − xᵀw)² = Σ⁻¹E[xy] = Σ⁻¹E[xμ(x)].
**Theorem (general form; decomposition as in [Buja et al.](https://arxiv.org/pdf/1404.1578) sections 3.2-3.3, pp. 6-8; White 1980 is the origin they cite, not opened).** For every w,
E(y − xᵀw)² = E(y − μ(x))² + E(μ(x) − xᵀw*)² + (w − w*)ᵀΣ(w − w*).   (3)
Noise, nonlinearity, estimation error. Proof (ours): split y − xᵀw = ε + η(x) + xᵀ(w* − w) with ε = y − μ, η = μ − xᵀw*; E[ε f(x)] = 0 for every f, and E[η x] = 0 by the population normal equations, so all cross terms vanish. It is the projection theorem of section 2 in L² instead of R^B.
**Consequences.** Least squares on samples estimates w*, the best *linear* approximation to μ, whether or not μ is linear. But when η ≠ 0, w* **depends on where the inputs are drawn** (Buja Prop. 4.1 and section 4.2). Worked (ours): μ(x) = x². x uniform on [0,1]: w* line is x − 1/6. Uniform on [1,2]: 3x − 13/6 (slope 2a+1 on [a, a+1]). Same law of y|x, different "effect of x". Also the usual standard error σ²(XᵀX)⁻¹ is wrong then, and also under unequal noise variance; the robust "sandwich" (XᵀX)⁻¹ [Σ_b r_b² x_b x_bᵀ] (XᵀX)⁻¹ remains consistent for both (Buja, abstract and introduction; often credited to White; earlier origins not checked).
**Galton recovered.** One standardised feature and target: w* = correlation ρ, |ρ| ≤ 1, so predictions are pulled to the mean; regressing x on y also has slope ρ, not 1/ρ. That is Galton's 2/3 against 1/3 (his two slopes differ because mid-parent and child spreads differ: product of the two slopes = ρ² = 2/9, ours from his numbers; his are rounded graphical estimates).

## 5. Computing it: conditioning

- κ(X) = s_max/s_min. **κ(XᵀX) = κ(X)²** (from the SVD).
- **Sensitivity of the problem itself** ([LAPACK Users' Guide, further details](https://www.netlib.org/lapack/lug/node83.html), for backward stable solvers): relative error ≲ p(n)ε { 2κ/cos θ + tan θ · κ² }, where θ is the angle between y and col(X), sin θ = ‖r‖/‖y‖. So with a small residual the error scales like κ, with a large residual like κ², whatever the solver. The normal equations pay κ² even when the residual is zero.
- **Läuchli-type example** (name from numerical-analysis folklore, not checked: do not name it; computed here): X = [[1,1],[e,0],[0,e]], y = (2,e,e); exact solution (1,1), κ ≈ √2/e. XᵀX = [[1+e², 1],[1, 1+e²]]. At e = 1e-8 in float64, 1 + e² rounds to 1, XᵀX is singular and the solve fails; an SVD-based `lstsq` on X returns (1,1). In float32 the same happens at e = 1e-4. A good check for `checks/linear.py`.
- **Methods.** Normal equations + Cholesky: forming XᵀX about Bd², factorising d³/3 ([Boyd and Vandenberghe](https://web.stanford.edu/~boyd/cvxbook/), appendix C: Cholesky n³/3). QR: X = QR, solve Rw = Qᵀy by back substitution (Murphy section 11.2.2.3, p. 375); Householder QR costs about 2Bd² − (2/3)d³ (Boyd, appendix C, PDF p. 696, form 2p²(n − p/3)). So QR costs about twice the normal equations when B ≫ d and buys κ in place of κ². SVD costs more and also handles rank deficiency, by dropping singular values below a threshold (LAPACK `RCOND`).
- **What libraries do** ([LAPACK LLS drivers](https://www.netlib.org/lapack/lug/node27.html)): `xGELS` (QR, full rank), `xGELSY` (complete orthogonal factorisation), `xGELSS`/`xGELSD` (SVD, minimum-norm). Murphy (p. 375): scikit-learn's linear fit calls SciPy `lstsq`, which calls DGELSD. (Do not state torch defaults; not checked.)
- Bishop p. 143: near-collinear columns make direct solution of the normal equations numerically difficult and weights large; use the SVD; regularisation makes the matrix non-singular.
- Attribution of QR for least squares to Golub 1965 (Numerische Mathematik 7): not opened.
- Two different things, keep apart: **numerical** ill-conditioning (rounding, fixed by better algorithms) and **statistical** collinearity (variance σ²/s_j², fixed only by more or different data or by bias, i.e. `ridge`).

### Collinearity evidence (ISLP, Credit data, pp. 106-109)
Regress card balance on age and limit: limit coefficient 0.173, s.e. 0.005. On rating and limit (nearly copies): limit 0.025, s.e. 0.064, p = 0.70; rating 2.202, s.e. 0.952. The standard error grows 12-fold (Table 3.11, p. 108). VIFs of age, rating, limit together: 1.01, 160.67, 160.59. Dropping rating moves R² only from 0.754 to 0.75. Predictions fine, individual weights not. Figure 2 below.

## 6. Gradient descent and what it chooses

Loss ½‖Xw − y‖², w_{k+1} = w_k − ηXᵀ(Xw_k − y). (The mean loss rescales η by 2/B.)
**Exact solution of the iteration (ours/standard).** In the singular basis, with w_0 = 0:
w_k = Σ_j [1 − (1 − ηs_j²)^k] (u_jᵀy / s_j) v_j.   (4)
From general w_0 the null-space part of w_0 never moves (gradients lie in the row space), and each row-space error is multiplied by (1 − ηs_j²) each step.
**Result** ([Hastie et al.](https://arxiv.org/pdf/1903.08560), Proposition 1, p. 9): from w_0 = 0 with 0 < η ≤ 1/λ_max(XᵀX), w_k → X⁺y, the minimum-norm least-squares solution. Proof: converges to a least-squares solution; all iterates lie in the row space; only one solution does. (4) shows it converges for any η < 2/s_max². From general w_0 the limit is the solution closest to w_0.
**Speed (standard, ours).** Error along v_j decays as |1 − ηs_j²|^k. Best fixed step η = 2/(s_max² + s_min²) (nonzero s) gives factor (κ² − 1)/(κ² + 1) per step, so about κ² steps per unit of log accuracy: for κ = 100 about 5,000 steps to shrink e-fold. Hence standardise features (Murphy p. 376). Ferry: eigenvalues of XᵀX 0.838 and 7.162, so sum-loss step must be below 0.279; the old code's mean-loss step 0.2 is below its limit 0.419.
**Early stopping is a filter.** Factor in (4) is near 1 for s_j² ≫ 1/(ηk) and near ηk s_j² for small ones, like ridge's s²/(s² + λ) with λ ≈ 1/(ηk). [Ali, Kolter and Tibshirani 2019](https://arxiv.org/pdf/1810.10082), Theorem 1: under y = Xw* + noise, gradient flow at time t has estimation risk at most 1.6862 times that of ridge with λ = 1/t, for all w*, all t, any X (their t and λ are on the (1/n) loss scale).
**Implicit bias, general statement** ([Gunasekar et al. 2018](https://arxiv.org/pdf/1802.08246), Theorem 1): for any loss with a unique finite minimiser per example and data that can be fit exactly, mirror descent with strongly convex potential ψ (gradient descent is ψ = ½‖w‖²), if it reaches zero loss, reaches the interpolator closest to w_0 in the Bregman divergence, whatever the step sizes. For gradient descent: closest in ℓ2. The algorithm, not the loss, picks the solution. This does **not** transfer unchanged to logistic loss (no finite minimiser; see Soudry et al., not opened here) or to deep networks.
**Scale.** d = 10⁶ makes XᵀX 10¹² entries (4 TB in float32); a gradient step costs about 2Bd.

## 7. More weights than examples

With d > B and rank B, infinitely many w give zero training error; take X⁺y = Xᵀ(XXᵀ)⁻¹y = lim_{λ→0⁺} (XᵀX + Bλ I)⁻¹Xᵀy (Hastie eq. 4-5).
**Bias and variance** (Hastie Lemma 1, p. 9; y = xᵀw* + ε, risk = E over x of (xᵀŵ − xᵀw*)², given X): bias = w*ᵀΠΣΠw*, Π = I − X⁺X the projection onto null(X); variance = (σ²/B) tr(Σ̂⁺Σ), Σ̂ = XᵀX/B. Reason for bias: ŵ can only lie in the B-dimensional row space, so the part of w* outside it is lost.
**Theorem** (Hastie Theorem 1, p. 10). Features with i.i.d. entries, mean 0, variance 1, finite 4+η moment (Σ = I), ‖w*‖² = r², d/B → γ. Almost surely the risk (excess over noise) tends to
σ² γ/(1 − γ) for γ < 1;   r²(1 − 1/γ) + σ²/(γ − 1) for γ > 1.   (5)
Derive the ideas (ours): for Gaussian rows the row space is a uniformly random B-dimensional subspace, so on average a fraction 1 − B/d of ‖w*‖² is missed (Hastie section 3.1); the variance is σ² tr((XᵀX)⁺), which blows up when the smallest singular value of a nearly square X approaches 0. The full proof needs random matrix theory; do not fake it. The under-parametrised half also holds for general Σ (Proposition 2). For Gaussian X there are exact finite-sample formulas, σ²d/(B − d − 1) for d < B − 1 (recalled, not opened; omit or derive).
**Reading** (SNR = r²/σ²; pp. 10-11). Peak at γ = 1. For SNR > 1 there is a local minimum at γ = √SNR/(√SNR − 1); for SNR ≤ 1 the risk falls towards r² from above and never beats predicting zero (risk r²). With well-specified isotropic features **the global minimum is always in the under-parametrised regime**: a second descent exists, but it does not win. At σ² = 1, r² = 5: risk 1 at γ = 0.5; 3.5 at γ = 2 (computed from (5)).
**When overparametrising can win** (Hastie sections 5 and 6, Fig. 1): under misspecification (features missing) or when w* aligns with the top eigenvectors of Σ (latent-factor model), the global minimum can be past γ = 1.
**Ridge removes the peak** (Hastie Corollary 5, PDF p. 21): the best penalty is λ* = σ²γ/r² (on their (1/B) loss), and tuned ridge beats min-norm at every γ and SNR. At γ = 1, σ² = 1, r² = 5 its limiting risk is about 1.79 (ours, from Marchenko-Pastur: check). [Nakkiran et al.](https://arxiv.org/pdf/2003.01897), Theorem 1: in well-specified isotropic Gaussian regression, optimally tuned ridge risk never increases when a sample is added, at every finite n and d.
**Benign overfitting** ([Bartlett, Long, Lugosi, Tsigler](https://arxiv.org/pdf/1906.11300), Theorem 4, p. 5): for subgaussian linear regression, the min-norm interpolator can have near-zero excess risk only if the covariance spectrum has many small, roughly comparable eigenvalues whose sum is small compared with B, after a few large ones (effective ranks r_k = Σ_{i>k}λ_i/λ_{k+1}, R_k = (Σ_{i>k}λ_i)²/Σ_{i>k}λ_i²). So noise is spread over many unimportant directions. State qualitatively.
**History.** The name "double descent" is [Belkin, Hsu, Ma, Mandal](https://arxiv.org/pdf/1812.11118) (PNAS 2019), with evidence on random features, networks and forests. The phenomenon for minimum-norm linear fits is older: [Loog et al., "A brief prehistory of double descent"](https://arxiv.org/pdf/2004.04328) cite Vallet et al. 1989 (learning curves), Opper et al. 1990 (theory), Duin 2000 (feature curves on real data). Those originals not opened.

## 8. Leverage and outliers

ŷ = Py, so ∂ŷ_b/∂y_b = P_bb = h_b: leverage is how much a point's own target moves its own fit. 0 ≤ h_b ≤ 1, Σ_b h_b = tr P = rank X = d. With intercept h_b ≥ 1/B. One feature: h_b = 1/B + (x_b − x̄)²/Σ(x − x̄)² (ISLP eq. 3.37, p. 105; average h is (p+1)/n there, p features plus intercept).
Var(r_b) = σ²(1 − h_b): high-leverage points pull the line to themselves and hide in the residuals. Studentised residual r_b/(σ̂√(1 − h_b)).
**Leave-one-out identity (standard; ours to check, needs full rank after deletion, h_b < 1):** y_b − x_bᵀŵ_{(−b)} = r_b/(1 − h_b), and ŵ − ŵ_{(−b)} = (XᵀX)⁻¹x_b r_b/(1 − h_b) (by Sherman-Morrison). Influence = leverage × residual. Ferry check: 0.5/(1/6) = 3, −1/(2/3) = −1.5, 3. Cook's distance (1977, not opened) combines both.
**Squared loss.** The estimate is linear in y, so one target moved by δ moves ŵ by (XᵀX)⁻¹x_b δ without bound. Absolute or Huber loss bounds the pull of the residual, not of leverage (Huber 1964, not opened; recall).
**Evidence** (ISLP pp. 104-106, simulated): an ordinary-x outlier (observation 20, studentised residual about 6) barely moves the line but changes residual standard error from 0.77 to 1.09 and R² from 0.892 to 0.805; removing the high-leverage point 41 moves the line much more. In two correlated features a point can be unremarkable in each and extreme jointly. Figure 4.

## 9. What a coefficient says

**Partialling-out theorem** (Frisch-Waugh 1933, Lovell 1963; Yule 1907 earlier; originals not opened). Split X = [x_j, Z]. Let x̃ and ỹ be the residuals of x_j and y after regression on Z. Then ŵ_j = x̃ᵀỹ/x̃ᵀx̃. Proof (ours): y = ŵ_j x_j + Z ŵ_Z + r with r ⊥ x_j, Z; apply the residual maker M = I − P_Z: ỹ = ŵ_j x̃ + r (Mr = r); dot with x̃, and x̃ᵀr = 0. So a weight is the slope on the part of the feature the other features cannot explain. "Holding others fixed" is a statement about this arithmetic, not an experiment.
**Omitted variable (ours/standard).** Fit y on X_1 only when the full fit is X_1ŵ_1 + X_2ŵ_2 + r: short weights = ŵ_1 + (X_1ᵀX_1)⁻¹X_1ᵀX_2 ŵ_2. Stops example: full (2 per km, 3 per stop); regression of stops on km has slope 0.6; 2 + 3·0.6 = 3.8.
**Evidence** (ISLP Advertising data, pp. 80-83; n = 200 markets): newspaper alone has slope 0.055 (s.e. 0.017, p = 0.0012); with TV and radio it is −0.001 (s.e. 0.0059, p = 0.86), radio 0.189. Correlation of newspaper and radio 0.354. ISLP's analogy: ice cream sales "predict" shark attacks until temperature is included (p. 83).
**Causes.** A coefficient is a property of the joint distribution and of the list of features. It equals a causal effect only under assumptions from outside the data, e.g. that the other features include every common cause and nothing caused by x_j. Adding a variable can also create bias: if c = x + y + noise (a consequence of both) and y is independent of x, regressing y on x and c gives x a nonzero weight (ours; e.g. c = x + y exactly gives weight −1). Randomising x_j is what removes the dependence on other causes. Reading every coefficient of one adjusted model as an effect is called the "Table 2 fallacy" (Westreich and Greenland, Am. J. Epidemiology 2013; **not opened**, name only). Pearl's *Causality* not opened.
**Prediction is not intervention**: the 3.8 is good for guessing a similar route and wrong for deciding what straightening the route would save.

## 10. Variants, limits, open questions, checks

| Variant | Changes | Gains | Costs |
| --- | --- | --- | --- |
| Weighted / generalised LS | weights Σ⁻¹ | best linear unbiased under unequal or correlated noise | Σ must be known or estimated |
| Ridge | + λ‖w‖² | stable, lower variance, unique | bias, choose λ |
| Lasso | + λ‖w‖₁ | exact zeros | bias, no closed form |
| Least absolute deviations / Huber | loss | bounded pull of outlying targets | no closed form; estimates median-like target |
| Total least squares / PCA | orthogonal misses | errors in x too | depends on units |
| Basis functions / kernels | features φ(x) | nonlinear in x, still linear in w (SSBD 9.2.2; Bishop 3.1) | choose φ; more variance |
| Multiple outputs | W matrix | same solve per column (Bishop 3.1.5) | ignores output correlation in the estimate |

**Inside networks** (old `everywhere`): a linear layer is this map; for squared error the gradient is residual × input. Linear probes: see `interpretability`. Power-law scaling fits are lines in log-log coordinates (`kaplan-scaling`).
**Limits.** Linear in the features chosen by hand; extrapolation is unconstrained (the ferry formula at 30 wagons); noise in x shrinks slopes towards zero (classical errors-in-variables: factor var(x)/(var(x)+var(noise)), standard, not sourced here); dependent examples break the variance formulas; a small training error says nothing when d ≥ B.
**Open.** Which spectra and features make interpolation harmless outside linear and near-linear models; how far implicit-bias results extend to deep nonlinear networks.
**Check-yourself ideas.** (a) Duplicate a column: which quantities change? (predictions no; X⁺y splits the weight equally). (b) GD started at w_0 ≠ 0 with d > B: limit is w_0 + X⁺(y − Xw_0). (c) Why can the training error not rise when a feature is added, and what happens at d = B? (d) Every target is measured twice (rows duplicated): ŵ unchanged, formula variance halves though no new information if the errors are copies; which assumption broke? (e) Noise variance doubles at large x: still unbiased? still best? are the standard errors right? (f) At γ = 2, σ² = 1, for which r² does min-norm beat predicting zero? r² > 2 (from r²/2 + 1 < r²).

## 11. Figures, sources, gaps

### Figures (cropped, viewed; in `public/figures/linear/`; licences not checked except where stated: record URL and "licence unchecked" in `book/reviews/linear.md`; Galton 1886 is out of copyright)

1. `galton-regression.webp`: Galton's Plate IX(a). Caption: "Galton's regression lines. Children's median heights (circles, line CD) deviate from the population level M by about two thirds as much as their parents' average (line AB). Francis Galton, [Regression towards mediocrity in hereditary stature](https://galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf), 1886, plate IX, fig. a."
2. `projection.webp`: plane S spanned by two feature columns, target t, projection y. Caption: "Least squares drops the target vector t at a right angle onto the plane spanned by the feature columns; the foot y is our Py and the black segment is the residual. Christopher Bishop, [Pattern recognition and machine learning](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf), fig. 3.2, p. 143." His φ_1, φ_2 are columns of X, in B dimensions.
3. `collinearity-valley.webp`: contours of squared error. Caption: "Contours of the residual sum of squares. With unrelated features (left) the minimum is a bowl; with two nearly copied features (right) it is a narrow valley along which very different weights fit almost equally well. James, Witten, Hastie, Tibshirani and Taylor, [An introduction to statistical learning](https://www.statlearning.com/), fig. 3.15, p. 107." Note axis scales differ; black dot is the fit.
4. `leverage.webp`: rearranged: top left the fit with and without point 41 (20 is an outlier, 41 high leverage), top right studentised residual against leverage, bottom two correlated features with one jointly unusual point. Caption: "Outlier (20) against high leverage (41). Below, a point unremarkable in each feature alone is far from the joint cloud. James et al., [An introduction to statistical learning](https://www.statlearning.com/), fig. 3.13, p. 105, panels rearranged."
5. `double-descent.webp`: risk (5) against γ for four SNR. Caption: "Limiting risk of the minimum-norm fit against γ = d/B (dots: simulations with 200 examples). The risk diverges at γ = 1, falls again, and for these well-specified isotropic features never returns below its best value on the left. Dotted lines are the risk of predicting zero. Hastie, Montanari, Rosset and Tibshirani, [Surprises in high-dimensional ridgeless least squares interpolation](https://arxiv.org/pdf/1903.08560), fig. 2." Here σ² = 1 and r² equals the SNR.
6. `wrong-model.webp`: curve μ(x), best line, noise and nonlinearity. Caption: "When the mean is curved, the miss of the best line splits into nonlinearity η and noise ε. Buja et al., [Models as approximations I](https://arxiv.org/pdf/1404.1578), fig. 1, p. 7." Their β ↔ our w*, δ = η + ε.

Priority if five: 2, 5, 3, 1, 6, then 4.

### Source ids for `book/sources.json`
Existing: `bishop`, `cs229` (chapter 1, normal equations), `linreg` (d2l section 3.1). New: Legendre 1805, Gauss 1809, Stigler 1981, Galton 1886, Corielli 2025, Hansen 2022, Portnoy 2022, Pötscher-Preinerstorfer, Buja et al., LAPACK guide, Murphy, ISLP, SSBD (`kernels` may add these two), Boyd (`convexbook` exists), Hastie et al., Bartlett et al., Belkin et al., Loog et al., Gunasekar et al., Ali et al., Nakkiran et al. Check for existing ids first.
Folders: legendre05, gauss09 (OCR text `davis.txt`), stigler81, galton86, yule-betas, hansen-gm, portnoy-gm, potscher-gm, buja-models, lapack-lls, hastie-ridgeless, bartlett-benign, belkin-dd, loog-prehistory, gunasekar18, ali-earlystop, nakkiran-opt. Books in `/mnt/data/vault/books/`.

### Not opened or not verified
Adrain 1808/9; Laplace; Gauss 1821-23; Markov 1912; Aitken 1935; Yule 1897/1907 (only Corielli); Aldrich 2005 (abstract via search); Frisch-Waugh; Lovell; Golub 1965; Cook 1977; Huber 1964; White 1980; Westreich-Greenland; Vallet, Opper, Duin. CS229 and d2l not reopened. Bartlett, Belkin, Gunasekar, Ali: theorem statements or abstracts only, proofs unread. The Gauss quotation is from an OCR of the Davis translation (checked for sense, not against page images).
