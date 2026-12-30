# Source pack: `variance` (second central moment, covariance, averages)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard and have the finisher check it. Numbers marked ours are recomputed by `book/packs/variance-check.py`. Page numbers are **PDF pages** of the files in section 13. [A] marks appendix material. log is natural.

## 0. Assignment

- `src/graph.ts`: tier 0, **full**, after `expectation`, needs `expectation`. Question "How do we measure typical squared spread around an average?" Idea "Variance is the expected squared deviation from the mean."
- `book/chapter-plans/variance.md` has **no entry** for this chapter (searched). The frame below is this pack's proposal.
- No `book/chapters/variance.mdx` exists: no section ids, figures or interactive code to preserve. `book/exercises/variance.yaml` has no `variance` card. The graph's "evaluation" link to `variance` says: "A benchmark score is a sample mean. Its error falls with the square root of the number of questions." Section 6 below states the condition that sentence needs.
- Dependants: `gaussians`, `monte-carlo`, `statistical-bias-variance`, `linear`, `pca`, `adam`, `initialisation`, `batchnorm`, `layernorm`, `scaling`, `rmsnorm`, `vae`, `diffusion`.
- **Owns:** variance, standard deviation, covariance, correlation, variance of sums and averages, covariance matrix (to the depth of quadratic forms and the trace), total variance.
- **Leaves:** existence and linearity of E to `expectation`; laws of large numbers, standard errors and interval estimates to `monte-carlo`; bias, mean squared error of estimators to `statistical-bias-variance`; the SGD convergence bound and noise floor to `sgd`; layer-by-layer propagation to `initialisation`; the d_h argument to `scaling`; the Gaussian to `gaussians`. Link, do not re-prove.

## 1. The entry (proposed)

**Essence** (two sentences). Variance is the second central moment E(X - EX)^2, the expected squared distance of a random variable from its mean. The variance of a sum is the sum of **all** pairwise covariances, so an average of B terms has variance near sigma^2/B only when the off-diagonal covariances are negligible.

**Core statement.**
> **Variance of an average.** Var((1/B) sum X_i) = (1/B^2) sum_i sum_j Cov(X_i, X_j). For a common variance sigma^2 and pairwise correlation rho this is rho sigma^2 + (1 - rho) sigma^2 / B, which decreases to rho sigma^2, not to zero.

**Professor's framing.** The student already knows how to take a mean, and linearity of expectation never asked about dependence. The second moment does ask. A variance is a quadratic form, and expanding a square of a sum produces one term for each pair. Nearly everything students get wrong here (error bars over correlated runs, "batch of B divides noise by B") is the omission of the B(B-1) pair terms. Teach the expansion once, then vary only the assumption about the pairs: independent, uncorrelated, equicorrelated, sampled without replacement, coupled by a shared batch.

**Question.** The student can compute E f(Z), but cannot say how far one draw or one batch mean is likely to be from it, or when averaging helps.

**Main result.** For X_i with E X_i^2 < infinity: Var(sum a_i X_i) = sum_ij a_i a_j Cov(X_i, X_j) = a^T Sigma a >= 0. If the X_i are pairwise uncorrelated with common variance sigma^2, Var(Xbar) = sigma^2/B.

**Sections** (technical titles).
1. Introduction and history: two laws with one mean.
2. The second central moment.
3. Covariance and correlation.
4. Variance of sums and averages.
5. Correlated and finite-population averages.
6. Concentration and error bars (Chebyshev).
7. Total variance (optional in a first reading, keep in body: it explains section 8).
8. Batch losses with shared negatives (TinyCLIP toy).
9. Evidence: correlated repetitions in benchmarks.
10. Limits, check yourself. Appendices: sample variance and n - 1; numerical computation.

**Abstract must state the limit:** variance is one number about spread; it does not determine tail probabilities (only bounds them), does not measure nonlinear dependence through covariance, and does not exist for every integrable law.

## 2. Introduction and history

**Start.** A fair X = +1 or -1, and a Y equal to -5, 0, +5 with probabilities 0.02, 0.96, 0.02 (ours). Both have mean 0 and variance 1. So the mean cannot separate "always 1 away" from "usually exact, rarely 5 away", and the variance cannot either. The example shows what variance adds (scale) and what it omits (shape). P(|X| >= 3) = 0, P(|Y| >= 3) = 0.04.

**Why the square.** E(X - EX) = 0 always, so signed deviations cancel. E|X - EX| is a legitimate spread measure; the square is chosen because it is differentiable and obeys a Pythagorean identity (Blitzstein and Hwang, PDF p. 189). Do not claim absolute deviation is wrong. State the practical cost: the square weights large deviations heavily, and Var has squared units, so report sd = sqrt(Var).

**History (only what was opened).**
- **Bienayme and Chebyshev.** The inequality P(|X - mu| >= eps) <= Var X / eps^2 "appeared much earlier in a work by Bienayme" than Chebyshev's use of it; it was long called Bienayme-Chebyshev (Grinstead and Snell, PDF p. 318, citing Maistrov). Chebyshev, "On Mean Values", 1867 (their footnote, p. 321). Neither original was opened.
- **1713.** Jacob Bernoulli's law of large numbers, *Ars Conjectandi*, proved without this inequality and with much more work (Grinstead and Snell, PDF p. 318).
- **1918, Fisher** introduced the statistical term "variance" for the mean of the squared deviations, in "The correlation between relatives on the supposition of Mendelian inheritance" ([Charlesworth and Edwards 2018](https://1siecledefisher.sciencesconf.org/data/pages/Charlesworth_et_Edwards_2018_Significance_A_century_of_variance.pdf), PDF p. 2). His subject was splitting the variability of a trait into causal components, the ancestor of section 7. Say "introduced the term", not "invented the quantity": standard deviation is older. The 1918 paper itself was not opened.

**Questions the chapter answers:** how to compute spread; how spreads of sums combine; when averaging B draws helps by 1/B; what dependence does to that; how much of a spread is explained by a grouping.

## 3. The second central moment

**Definition.** For E X^2 < infinity, with mu = EX: Var X = E(X - mu)^2, sd X = sqrt(Var X) (Blitzstein PDF pp. 188-189; Grinstead PDF p. 265). E|X| < infinity alone does not suffice: for P(X > x) = x^(-a), x >= 1, with 1 < a <= 2, the mean a/(a-1) is finite and E X^2 is infinite (ours, standard: E X^2 = integral of a x^(1-a) over x >= 1 diverges).

**Identities.**
1. Var X = E X^2 - mu^2. Proof: expand (X - mu)^2 and use linearity (Grinstead Theorem 6.6, PDF p. 266; Blitzstein Theorem 4.6.2, p. 189).
2. Var(aX + c) = a^2 Var X (Grinstead Theorem 6.7, p. 267).
3. Var X >= 0, with equality iff X = mu with probability 1 (Blitzstein p. 189). Proof: a nonnegative variable with mean 0 is 0 almost surely.
4. **The mean is the best constant.** E(X - c)^2 = Var X + (mu - c)^2 (ours, standard: write X - c = (X - mu) + (mu - c); the cross term has mean 0). So min over c is Var X, attained at c = mu. This one line is used by `statistical-bias-variance`, `linear` and section 7.
5. Independent copy: Var X = (1/2) E(X - X')^2 (ours, standard: expand). Useful for pair sums.

**Examples.**
- Fair die: E X = 7/2, E X^2 = 91/6, Var = 35/12, sd = 1.708 (Grinstead prints 1.707, pp. 265-266; sqrt(35/12) = 1.7078. Print 1.71).
- Bernoulli(p): Var = p(1 - p) <= 1/4 (Grinstead p. 269).

## 4. Covariance and correlation

**Definition.** Cov(X, Y) = E[(X - EX)(Y - EY)] = E XY - EX EY (Blitzstein Definition 7.3.1, PDF p. 343). Corr = Cov / (sd X sd Y) when both sd are positive.

**Properties** (Blitzstein p. 344): Cov(X, X) = Var X; symmetric; Cov(X, c) = 0; bilinear.

**Bound.** -1 <= Corr <= 1. Proof (Blitzstein Theorem 7.3.5, p. 347): after scaling to unit variance, 0 <= Var(X +- Y) = 2 +- 2 rho.

**Independence implies uncorrelated, not conversely** (Blitzstein Theorem 7.3.2, p. 344, with finite second moments). Exact finite counterexample (ours): X uniform on {-1, 0, 1}, Y = X^2. Cov = E X^3 - EX E X^2 = 0, yet Y is a function of X. Blitzstein's version uses X ~ N(0,1) (p. 344; figure 1 below). Covariance measures linear association only.

**Three notions to separate** where defined: independent (joint law factors), uncorrelated (Cov = 0), orthogonal (E XY = 0, equals uncorrelated only when a mean is zero). Also pairwise versus mutual independence: section 5 needs only pairwise uncorrelatedness.

**Covariance matrix.** For X in R^d, Sigma = E[(X - mu)(X - mu)^T], Sigma_ij = Cov(X_i, X_j). Then Var(a^T X) = a^T Sigma a (ours, standard: bilinearity), so Sigma is symmetric positive semidefinite, and singular iff some nonzero linear combination is constant. Also E||X - mu||^2 = tr Sigma. The trace form is the sigma^2 of `sgd` (variance summed over coordinates). Eigenvalues belong to `pca`.

## 5. Variance of sums and averages

**Theorem 1 (expansion).** Var(sum a_i X_i) = sum_i a_i^2 Var X_i + 2 sum_{i<j} a_i a_j Cov(X_i, X_j).
Proof: with Y_i = X_i - mu_i, the square (sum a_i Y_i)^2 = sum_i sum_j a_i a_j Y_i Y_j; take expectation by linearity (Durrett Theorem 2.2.1 proof, PDF p. 65; Blitzstein p. 344). Finite second moments make every product integrable (Cauchy-Schwarz).

**Corollary 1.** Pairwise uncorrelated X_i: variances add (Durrett Theorem 2.2.1, p. 64). Independence is sufficient and stronger than needed (Grinstead Theorem 6.8 proves the independent case, p. 267).

**Corollary 2.** Pairwise uncorrelated, common variance sigma^2: Var(Xbar) = sigma^2/B, sd = sigma/sqrt(B). For i.i.d., also E Xbar = mu (Grinstead Theorem 6.9, p. 268). Assumptions, listed one at a time: (a) each E X_i^2 finite; (b) Cov(X_i, X_j) = 0 for i != j; (c) equal variances. Equal means are needed only for E Xbar = mu. Halving the sd takes four times the draws.

**Counterexample for variances adding.** Y = -X: Var(X + Y) = 0 while Var X + Var Y = 2 Var X (Grinstead p. 267). Y = X: Var(2X) = 4 Var X.

**Figure 2** (die averages, n = 10 and 100): sd goes from sqrt(35/120) = 0.540 to sqrt(35/1200) = 0.171 (ours from Grinstead's 35/12).

**Bridge to SGD.** Put X_b = gradient of the loss at a fixed w on the b-th i.i.d. example. Coordinatewise application gives E||g - grad f||^2 = tr Sigma(w)/B. Two conditions to state: w is fixed (or condition on it), and examples are independent given w. Stop here and link `sgd` for what this does to descent. Do not reproduce the noise floor proof. Note tr Sigma(w) depends on w.

## 6. Correlated and finite-population averages

**Theorem 2 (equicorrelated).** Common variance sigma^2, common correlation rho for i != j:
Var(Xbar) = rho sigma^2 + (1 - rho) sigma^2 / B.
Proof: Theorem 1 has B diagonal terms sigma^2 and B(B - 1) off-diagonal terms rho sigma^2; divide by B^2. ([Hastie, Tibshirani and Friedman](https://hastie.su.domains/ElemStatLearn/), eq. 15.1, PDF p. 607, stated for positive rho.) It holds for any rho for which the covariance matrix exists, which is -1/(B - 1) <= rho <= 1 (ours: Var(Xbar) >= 0 gives the lower bound; so a long exchangeable sequence cannot be negatively correlated).

Effective number of independent draws: B_eff = B / (1 + (B - 1) rho) (ours, define it as sigma^2 / Var(Xbar)).

| rho \ B | 1 | 2 | 4 | 16 | 256 |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0.5 | 0.25 | 0.0625 | 0.0039 |
| 0.1 | 1 | 0.55 | 0.325 | 0.1563 | 0.1035 |
| 0.5 | 1 | 0.75 | 0.625 | 0.5313 | 0.502 |
| 1 | 1 | 1 | 1 | 1 | 1 |

(ours, sigma^2 = 1.) At B = 32,768, rho = 0.001 gives B_eff = 970 and rho = 0.01 gives B_eff = 99.7 (ours). These rho are hypothetical; TinyCLIP's are not measured. State that where used.

"Averaging cannot go below rho sigma^2" is for this model. In general the floor is the limit of (1/B^2) sum_ij Cov; correlations that decay fast enough (summable along a sequence) still give order 1/B (standard; not proved or sourced here, omit or check).

**Sampling without replacement.** A population of N values with variance sigma^2 (divide by N), a uniform sample of B distinct ones: Var(Xbar) = (sigma^2/B)(N - B)/(N - 1).
Proof (ours, short): all pairs have the same covariance c by symmetry. Summing all N draws gives a constant, so 0 = N sigma^2 + N(N - 1)c, so c = -sigma^2/(N - 1). Insert in Theorem 1. So rho = -1/(N - 1): the equality case of the lower bound at B = N. Blitzstein derives the indicator case, the finite population correction (PDF pp. 347-348).

Exact check (ours): population {1, 3, 5, 11}, mean 5, sigma^2 = 14, B = 2. With replacement: 16 ordered samples, Var = 7. Without: 12 ordered samples, Var = 14/3 = 7 x 2/3. Both unbiased. `sgd.md` has its own 0..9 example; use this one.

**Cost and choice.** Without replacement never increases the variance of a single batch mean. It says nothing about reshuffled epochs in SGD, where w depends on earlier batches (`sgd`).

| sampling | Cov between terms | Var of mean | use when |
| --- | --- | --- | --- |
| i.i.d. | 0 | sigma^2/B | fresh data, with replacement |
| without replacement | -sigma^2/(N-1) | (sigma^2/B)(N-B)/(N-1) | finite list, one batch |
| shared random effect | rho sigma^2 | rho sigma^2 + (1-rho) sigma^2/B | runs sharing a split, seed or set of choices |

**Shared effect model** (ours, the cleanest source of rho): X_i = S + e_i, S and e_i uncorrelated, Var S = s^2, Var e_i = t^2. Then Var Xbar = s^2 + t^2/B and rho = s^2/(s^2 + t^2). More i removes t^2 only.

## 7. Concentration and error bars

**Chebyshev.** For finite variance and eps > 0: P(|X - mu| >= eps) <= Var X / eps^2. Proof: Var X >= E[(X - mu)^2 1(|X - mu| >= eps)] >= eps^2 P(...) (Grinstead Theorem 8.1, PDF pp. 313-314, discrete; Durrett Theorem 1.6.4, p. 37, general). Sharp: X = +- eps with probability 1/2 each gives equality (Grinstead p. 314).

Applied to Xbar: P(|Xbar - mu| >= eps) <= sigma^2/(B eps^2), so the uncorrelated mean converges in probability (Durrett Theorem 2.2.3, p. 65). Example (Grinstead p. 318): p = 0.3, n = 100, eps = 0.1: bound 0.21, while the actual probability outside (0.2, 0.4) is about 1 - 0.962549 = 0.037. The bound uses the variance alone and is loose.

**Benchmark reading** (ours, with conditions). A score on n questions with i.i.d. correct/incorrect outcomes of success probability p has sd sqrt(p(1-p)/n): p = 0.8, n = 1000 gives 0.0126. This is variation over the draw of questions for a fixed model. Related questions (shared passage, shared template) add covariance; training-run variation is another source (section 10). Confidence intervals belong to `monte-carlo`.

## 8. Total variance

**Definition.** Var(Y | X) = E[(Y - E(Y|X))^2 | X] = E(Y^2|X) - E(Y|X)^2 (Blitzstein Definition 9.5.1, PDF p. 449). It is a random variable, a function of X.

**Theorem 3.** For E Y^2 < infinity: Var Y = E Var(Y|X) + Var E(Y|X).
Proof (Blitzstein Theorem 9.5.5, p. 451): with g(X) = E(Y|X), the tower property gives E Var(Y|X) = E Y^2 - E g^2, and Var g = E g^2 - (EY)^2. Add.

Within-group and between-group variation (p. 451; figure 3). The wrong rule Var Y = sum P(A) Var(Y|A) drops the between term: for Y ~ Bernoulli(1/2) conditioned on Y itself, it gives 0 against 1/4 (p. 452).

**Link to section 6** (ours): in X_i = S + e_i with S, e independent and E e = 0, conditioning on S gives E Var(Xbar|S) = t^2/B and Var E(Xbar|S) = s^2: Theorem 2 is total variance. Conditionally independent does not imply independent.

## 9. Batch losses with shared negatives

Same toy as `expectation.md` section 8 (ours; not TinyCLIP's data or scores). Concepts a (prob. 3/4) and b (1/4); a pair is an image and caption of one concept; batch of B i.i.d. pairs. Student logit ln 3 if concepts match, else 0; teacher ln 9 or 0. Row loss l_i = cross-entropy of the student row against the teacher row (affinity), or against the diagonal (hard). Image-to-text only.

TinyCLIP's affinity loss is CE(student, teacher batch softmax) in both directions ([Wu et al. 2023](https://arxiv.org/pdf/2309.12314), eqs. 1-3, PDF p. 3). The paper sums the two directions; the released code averages (`affinity.md`).

**Point.** The pairs are i.i.d., but the row losses are **not**: every row's softmax denominator contains every other pair. Corollary 2 does not apply to l_1..l_B, although expectation is still linear.

**B = 2, exact.** The two rows of a batch are always equal (both match or both differ), so Corr = 1 and averaging them does nothing. Affinity: l = ln 2 = 0.693147 with probability 5/8 and 0.397502 with probability 3/8; mean 0.582296, variance (5/8)(3/8)(0.295645)^2 = 0.020480. Var of the batch mean = 0.020480, twice the naive 0.010240. Hard loss: 0.038532 against 0.019266.

**Larger B** (ours, exact enumeration):

| B | affinity: Var l_1 | Corr(l_1,l_2) | Var batch mean | Var l_1 / B | ratio |
| --- | --- | --- | --- | --- | --- |
| 2 | 0.020480 | 1.000 | 0.020480 | 0.010240 | 2.00 |
| 3 | 0.021155 | 0.665 | 0.016424 | 0.007052 | 2.33 |
| 4 | 0.020007 | 0.556 | 0.013340 | 0.005002 | 2.67 |
| 8 | 0.016815 | 0.404 | 0.008053 | 0.002102 | 3.83 |

Hard loss ratios at B = 2, 3, 4, 8: 2.00, 2.09, 2.14, 2.22. Table satisfies Theorem 2 exactly (the rows are exchangeable), with rho and Var l_1 both depending on B. So the B -> infinity behaviour cannot be read from one B. In this toy the correlation falls with B; do not claim a rate, or that TinyCLIP behaves this way. The mean also changes with B (`expectation.md`: the target R_B depends on B).

**Total variance, B = 2**, conditioning on the concept of anchor 1: affinity means 0.619246 (a) and 0.471444 (b), each with conditional variance 0.016384. Within 0.016384 + between 0.004096 = 0.020480. So 80% of the variance comes from whom the anchor was paired with, 20% from which anchor it is.

**Consequence to state.** The relevant unit that is independent here is the batch (of distinct i.i.d. draws), not the row. An error bar for a mean batch loss should be computed across independent batches, not across rows of one batch (ours). The same applies to the gradient, but no gradient variance was computed; `sgd`'s sigma^2/B assumes a loss that is a sum of per-example terms, which a batch contrastive loss is not.

**TinyCLIP numbers** (`sampling.md`, from supplement PDF p. 1 Table 8): batch 32,768 on LAION-400M and 4,096 on YFCC-15M. No paper measures the row correlation or gradient variance. Say so.

## 10. Evidence: correlated repetitions

[Bouthillier et al. 2021](https://arxiv.org/pdf/2103.03098), "Accounting for variance in machine learning benchmarks" (MLSys), studies five deep learning case studies.
- With k performance measurements that each redo hyperparameter optimisation (ideal estimator), Var = sigma^2/k (eq. 6, PDF p. 6).
- With hyperparameters fixed once and only other sources redrawn, conditionally on that fixed choice xi: Var = V/k + ((k-1)/k) rho V, V = Var(R_e|xi), rho the average correlation (eq. 7, p. 6). This is Theorem 2 with their k = our B. It is also biased for the unconditional mean; keep variance, bias and MSE separate (eq. 8).
- Measured (section 3.3, p. 7): redrawing only weight initialisation gives "only a small improvement with k > 1"; in its best task it is worth about 2 ideal samples, however large k (checked up to 100). Redrawing only data splits is worth 2 to 10; all sources except hyperparameters, 2 to 100 across tasks.
- Cost: ideal k = 100 takes 1,070 hours against 21 for the fixed-hyperparameter version (p. 7).
- What it shows: more repetitions of one kind of randomness reach a floor. What it does not show: a universal rho, or that all benchmarks behave this way.
- **Check:** the text of the paper's Figure 5 caption on p. 7 says "VGG11 on CIFAR10" for the bottom panel, but the panel is labelled PascalVOC ResNet. Caption by the panel labels.
- Theory use of the same identity: bagging and random forests lower rho between trees because more trees cannot lower rho sigma^2 (Hastie et al., PDF p. 607).

## 11. Limits, and check yourself

**Limits.** Infinite variance (section 3); variance says little about skew or tails; standard deviation is not robust to one outlier; zero covariance is not independence; rho models exchangeable terms only; adding variances needs uncorrelatedness, not merely "random".

**Questions** (answers ours).
1. X has mean 2, variance 9. Var(3 - 2X)? E(X - 1)^2? Answers: 36; 10.
2. Construct dependent X, Y with Var(X+Y) = Var X + Var Y. Answer: X uniform {-1,0,1}, Y = X^2.
3. Runs on one data split share its effect, so that over splits and seeds any two runs have correlation 0.5. What can 1,000 seeds on one split not remove? Answer: rho sigma^2, half the single-run variance.
4. New setting: a benchmark has 100 passages with 10 questions each, outcomes equicorrelated 0.3 within a passage, independent across, p = 0.5. Var of the score? Answer: per passage mean 0.25(0.3 + 0.7/10) = 0.0925; over 100 passages 0.000925, sd 0.0304, against 0.0158 if all 1,000 were independent.
5. Why does a duplicated batch (each example twice) not halve gradient variance? Answer: rho = 1 within pairs; Var = sigma^2/(B/2).

## 12. Appendices

**[A] Sample variance.** s^2 = (1/(n-1)) sum (X_i - Xbar)^2 is unbiased for i.i.d. finite variance. Proof (ours, standard): sum (X_i - Xbar)^2 = sum (X_i - mu)^2 - n (Xbar - mu)^2; expectation n sigma^2 - n sigma^2/n. It uses Corollary 2; under equicorrelation E s^2 = (1 - rho) sigma^2 (ours: n sigma^2 - n Var Xbar = (n-1)(1-rho) sigma^2). So correlated runs can show a small spread and a large error. This is worth a sentence in the body. sqrt(s^2) is not unbiased for sigma (Jensen).

**[A] Numerical computation.** E X^2 - mu^2 subtracts nearly equal numbers. Ours, float32, data 10000, 10001, 10002 (exact population variance 2/3): the two-sum formula returns 0.0; the running update M_k = M_{k-1} + (x_k - m_{k-1})(x_k - m_k), variance M_n/n, returns 0.6666667. The update is usually credited to Welford (1962), and the analysis to Chan, Golub and LeVeque (1983); **neither was opened**, so give the update as standard without credit, or verify first. Proof of the update (ours): expand sum_{i<=k}(x_i - m_k)^2 with m_k = m_{k-1} + (x_k - m_{k-1})/k.

## 13. Figures

All in `public/figures/variance/`, `.webp` under 30 KB, checked by eye scaled to 390 px wide, not in the app.

1. `blitzstein-correlation.webp`. Blitzstein and Hwang Figure 7.9, PDF p. 345. *Draws with positive, negative and zero correlation. Bottom right: Y = X^2 is determined by X and uncorrelated with it.* Section 4.
2. `grinstead-die-averages.webp`. Grinstead and Snell Figure 6.7, PDF p. 269 (panels restacked, ours). *Distribution of the average of n die rolls, n = 10 above and 100 below. Note the different horizontal ranges; the sd falls from 0.54 to 0.17.* Section 5.
3. `blitzstein-within-between.webp`. Blitzstein and Hwang Figure 9.7, PDF p. 452. *Total variance adds spread inside each group to spread of the group means.* Their X is the grouping variable. Section 8. The drawn group means are alike, so say the picture labels the two sources and gives no sizes.
4. `bouthillier-standard-error.webp`. Bouthillier et al. Figure 5, PDF p. 7. *Standard deviation of a mean of k accuracy measurements. Curves that flatten are correlated repetitions; the ideal estimator keeps falling.* Their k is our B; bands are uncertainty of the sd. Section 10.

**Licences.** Bouthillier: arXiv abstract page links CC BY 4.0. Grinstead and Snell: GNU Free Documentation License (PDF p. 1). **Blitzstein and Hwang: copyrighted textbook, the vault copy is a third-party download; reuse rights not established.** If that is unacceptable, drop figures 1 and 3 or redraw them.

## 14. Sources, and what could not be verified

| Source | Where | Used for |
| --- | --- | --- |
| Blitzstein and Hwang, *Introduction to Probability* ([book site](https://projects.iq.harvard.edu/stat110/home)) | vault; text `blitzstein` | definitions, covariance, finite population, total variance |
| [Grinstead and Snell](https://math.dartmouth.edu/~prob/prob/prob.pdf) | vault; text `grinstead` | examples, sums, Chebyshev, history note |
| [Durrett, PTE 5th ed.](https://services.math.duke.edu/~rtd/PTE/PTE5_011119.pdf) | `library/papers/durrett-pte5/` | exact conditions, weak law |
| [Hastie, Tibshirani, Friedman](https://hastie.su.domains/ElemStatLearn/) | text `esl-book` | eq. 15.1 |
| [Bouthillier et al.](https://arxiv.org/pdf/2103.03098) | `library/papers/bouthillier21/` | evidence |
| [Charlesworth and Edwards](https://1siecledefisher.sciencesconf.org/data/pages/Charlesworth_et_Edwards_2018_Significance_A_century_of_variance.pdf) | `library/papers/charlesworth18/` | the term |
| [Wu et al., TinyCLIP](https://arxiv.org/pdf/2309.12314) | `library/papers/tiny/` | loss |

**Not verified:** Fisher 1918, Bienayme 1853, Chebyshev 1867, Welford 1962 (not opened); Chan et al. 1983 (downloads returned HTML or failed certificate checks). Priority for standard deviation (not traced). Blitzstein's edition was not checked against the publisher's. TinyCLIP batch sizes are taken from `sampling.md`, not reopened. No measurement of correlation between TinyCLIP row losses exists in anything read.
