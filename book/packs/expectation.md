# Source pack: `expectation` (integral against a law, linearity, conditioning, population risk)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard and have the finisher check it. Numbers marked ours are checked by the script in section 13. Page numbers are **PDF pages** of the files in section 14. [A] marks appendix material. log is natural.

## 0. Assignment

- Tier full, on route (`src/graph.ts`): needs `random-variables`; question "What single number averages outcomes according to their probabilities?"; idea "Expectation is the probability-weighted average of a random variable's values."
- `book/chapter-plans/expectation.md` has only one line: "Weight possible values by probability. Monte-carlo estimates the result." This pack supplies the frame.
- No `book/chapters/expectation.mdx` exists, so there are no section ids, figures or interactive code to preserve. No `id="expectation"` link was found in `book/chapters`.
- **Owns:** the definition, existence, linearity, transforms (LOTUS as a computing rule, Jensen), conditional expectation and the tower property to the depth below, and the bridge to population risk.
- **Leaves:** random variables, laws and pushforwards to `random-variables`; variance and when variances add to `variance`; drawing to `sampling`; estimator error and standard errors to `monte-carlo`; the train-test gap to `generalisation`; entropy and cross-entropy to `entropy`, `cross-entropy`; affinity mimicking to `affinity`.
- `sampling`, `monte-carlo`, `entropy`, `kernel-regression`, `k-means`, `em`, `statistical-bias-variance` list it as a prerequisite, so linearity, indicators and conditional expectation must be usable after this chapter.

## 1. The entry (proposed)

**Essence.** E[f(Z)] is the integral of f against the law of Z. It is linear in f however the terms depend on one another, and it does not commute with a nonlinear function.

**Core statement.**
> **Expectation.** E f(Z) = ∫ f(z) P_Z(dz): weight each value of f by how much probability sits where f takes it. Sums pass through this integral whether or not the terms are independent; nonlinear functions, in general, do not.

**Question.** The student can average a list and can sum x·P(X = x), but cannot say what a training loss is an average *of*, why a mean over dependent batch rows is harmless, or why the loss of the mean differs from the mean loss.

**Main result.** For integrable X, Y (or both nonnegative): E[aX + bY] = a EX + b EY (nonnegative case needs a, b ≥ 0); E f(Z) = ∫ f dP_Z; E[E[Y | X]] = EY. For convex φ with both sides finite, E φ(X) ≥ φ(EX).

**Sections.**
1. Introduction and history: from the average of a list to the risk of a model.
2. Expectation as an integral against the law: sums, densities, one definition; when it exists.
3. Linearity: proof, the dependence it ignores, indicators, the cases where it fails.
4. Functions of random variables: E f(Z) without the law of f(Z); Jensen.
5. Conditional expectation: average within information, then average the information.
6. Population risk: the expectation a loss is meant to be.
7. A worked batch loss from the TinyCLIP objective.
8. Limits, check yourself. Appendices: the construction of the integral; exchanging E with limits and gradients.

**Abstract must state the limit:** the chapter defines the target number; it does not say how well a sample average approximates it (`monte-carlo`) or what happens after parameters are fitted on that sample (`generalisation`).

## 2. Introduction and history

Start: the mean of a list, (1/n) Σ x_i. Group equal values: Σ x · (fraction equal to x). Replace fractions by probabilities: Σ x P(X = x). This stops working when X is continuous or mixed, and it says nothing about f(Z) for Z a random image-caption pair. The integral against the law covers all of these.

Blitzstein and Hwang's grouped/ungrouped example (PDF pp. 169-170): the list 1,1,1,1,1,3,3,5 has mean 2 = (5/8)1 + (2/8)3 + (1/8)5. Good opening numbers.

Dated facts:
- **1654, Pascal and Fermat** correspond on dividing the stakes of an unfinished game ([Grinstead and Snell](https://math.dartmouth.edu/~prob/prob/prob.pdf), PDF pp. 40, 42, 250-251). Pascal values a position by averaging the values of the two positions that follow: at one game to two-win-needs-one, stake 64, he gets (64 + 32)/2 = 48 (pp. 250-251). This is the tower property in embryo; that reading is ours, say so or omit.
- **Huygens**, *Calculating in Games of Chance*: "the first systematic study of expected value" in Grinstead and Snell's words (p. 251). Proposition I: equal chances of a or b are worth (a + b)/2, argued from a fair game, not defined as a weighted average (pp. 251-252). The Latin original is usually dated 1657; the opened pages cite only a 1692 translation, so **verify 1657 before printing it**.
- **1906, Jensen**: Acta Mathematica 30:175-193 ([Boyd and Vandenberghe](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), PDF pp. 92, 126, 704; original not opened). Boyd p. 92 notes Jensen studied the midpoint case; the other forms carry the name.
- **1991, Vapnik**, "Principles of Risk Minimization for Learning Theory" (NIPS 4): states learning as minimising the risk functional R(w) = ∫ L(y, f(x, w)) dP(x, y) with P unknown, and replaces it by the empirical average ([paper](https://proceedings.neurips.cc/paper/1991/file/ff4d5fbbafdf976cfdc032e3bde78de5-Paper.pdf), PDF pp. 2-3). Do not say Vapnik introduced risk; statistical decision theory used the word earlier (history not traced here).

No source was opened for Lebesgue's integral or Kolmogorov's 1933 axioms and conditional expectation. Leave them out unless checked.

## 3. Expectation as an integral against the law

**Setting.** Z takes values in a space S with law P_Z (also written D for data): P_Z(A) = P(Z ∈ A). f: S → ℝ measurable.

**Definition** ([Durrett, *Probability: Theory and Examples*, 5th ed.](https://services.math.duke.edu/~rtd/PTE/PTE5_011119.pdf), PDF p. 36). For X ≥ 0, EX = ∫ X dP, possibly ∞. In general split X = X⁺ − X⁻ and set EX = EX⁺ − EX⁻ when at least one of the two is finite. X is **integrable** when E|X| < ∞.

**Change of variables** (Durrett Theorem 1.6.9, PDF pp. 40-41). If f ≥ 0 or E|f(Z)| < ∞, then

E f(Z) = ∫_S f(z) P_Z(dz).   (1)

Read it in the three cases:
- discrete: Σ_z f(z) p(z);
- density p on ℝ^d: ∫ f(z) p(z) dz;
- the empirical law of z_1..z_n (mass 1/n on each): (1/n) Σ f(z_i). So a dataset average is an expectation, under a different law. SSBD say exactly this for 0-1 loss: L_S(h) = L_{D=uniform over S}(h) ([Shalev-Shwartz and Ben-David](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf), PDF p. 46).

**Indicator.** E 1[Z ∈ A] = P(Z ∈ A) (Blitzstein Theorem 4.4.2, PDF p. 181). Every probability, including a test error rate, is an expectation.

**Proof idea of (1)** (Durrett pp. 40-41): check indicators (both sides are P_Z(B)), then finite sums of indicators by linearity, then nonnegative f as an increasing limit of such sums (monotone convergence), then f = f⁺ − f⁻. Name this as the standard four steps; full version in appendix A.

**What a mean does not say.** Different laws share a mean (Blitzstein Fig. 4.2, PDF p. 169). The mean need not be a value X takes. Spread is `variance`.

**Separate:** the *law* (a measure), the *random variable* (a function), the *expectation* (one number), the *sample average* (a random variable). A batch mean is the last; R(θ) is the third.

### When it does not exist
- **St. Petersburg** (Blitzstein Example 4.3.14, PDF p. 180): win 2^N where N is the toss of the first head. E 2^N = Σ 2^{-n} 2^n = ∞, although EN = 2. Capping the payout at 2^40 (about 1.1 × 10^12) gives expectation 41.
- **∞ − ∞** (ours): win or lose 2^N with a fair independent sign. Positive and negative parts both have infinite mean, so EX is undefined, even though the law is symmetric about 0. Symmetry does not give mean 0.
- The Cauchy law is the standard density example (Durrett Example 3.3.16, PDF p. 139; not read beyond the heading).

Condition to print beside every theorem: **integrable**, or **nonnegative** with ∞ allowed. A bounded loss is automatically integrable; log loss is unbounded and can have infinite mean (`cross-entropy`: q(x) = 0 < p(x)).

## 4. Linearity

**Theorem** (Durrett Theorem 1.6.1, PDF p. 37). If X, Y ≥ 0 or E|X|, E|Y| < ∞: E(X + Y) = EX + EY, E(aX + b) = a EX + b, and X ≥ Y implies EX ≥ EY. (For the nonnegative case use a ≥ 0.)

**Proof, finite sample space** (Blitzstein PDF pp. 170-171; same in Grinstead Theorem 6.2, PDF p. 239, via the joint law). Write the expectation "ungrouped", over outcomes s: EX = Σ_s X(s) P(s). The weights P(s) are the same for X and Y, so

EX + EY = Σ_s (X(s) + Y(s)) P(s) = E(X + Y).

The point to make: grouping by values of X and grouping by values of Y are different partitions, which is why one goes down to outcomes (Figure 2). Joint-law version: Σ_{x,y} (x + y) p(x, y) = Σ_x x p_X(x) + Σ_y y p_Y(y). Only marginals survive on the right.

**Why dependence does not matter.** Shuffling the Y column of a table of repeated draws changes the pairing but neither column sum (Blitzstein Fig. 4.4, PDF p. 172; Figure 3). Extreme case X = Y: E(2X) = 2 EX.

**What independence *is* needed for.** E(XY) = EX · EY (Grinstead Theorem 6.4, PDF pp. 241-242). Counter-example (ours): X = ±1 fair, Y = X: E(XY) = 1, EX EY = 0. Variances of sums need covariance terms (`variance`).

**Indicators: counting by linearity.** Grinstead Example 6.8 (PDF p. 240): the number of fixed points of a random permutation of n items has expectation n · (1/n) = 1 for every n, although the indicators are dependent. Coupon collector as a second example (Blitzstein PDF p. 179): E N = n Σ_{j≤n} 1/j.

**Batch version (ours), use it.** In a batch of B examples drawn from a law over concepts, let M count the ordered pairs (i, j), i ≠ j, that share a concept, with collision probability c = Σ_k π_k². Then EM = B(B − 1) c by linearity, although pairs sharing an index are dependent. With π = (3/4, 1/4), c = 5/8; for B = 4, EM = 7.5.

### Where linearity stops
1. **∞ − ∞.** X = 2^N, Y = −2^N: X + Y = 0 but EX + EY is undefined (ours).
2. **Infinitely many terms** need a condition. Durrett Example 1.5.6 (PDF p. 35): X_n = n·1[U ≤ 1/n], U uniform on (0,1). X_n → 0 for every U but EX_n = 1. Sufficient conditions for E lim = lim E: monotone convergence (0 ≤ X_n ↑ X) or dominated convergence (|X_n| ≤ Y, EY < ∞) (Durrett Theorems 1.6.6, 1.6.7, PDF p. 38). Nonnegative series: E Σ X_n = Σ E X_n always (Durrett exercise 1.5.6, p. 36, plus 1.6.6).
3. **A random number of terms.** If N is independent of i.i.d. integrable X_i with EN < ∞, then E Σ_{i≤N} X_i = EN · EX (condition on N; ours, standard). If N depends on the terms, it fails: X_1 = ±1 fair, N = 1 if X_1 = 1 else 0 gives E Σ = 1/2, EN · EX_1 = 0 (ours).
4. **A random coefficient.** E(W X) ≠ E(W) X̄ unless uncorrelated. Importance weights and attention weights are random coefficients.
5. **Choosing after looking.** Linearity gives E[min] ≤ min E[·] only as an inequality, see section 7.

## 5. Functions of random variables

**LOTUS** (Blitzstein Theorem 4.5.1, PDF pp. 187-188): E g(X) = Σ g(x) P(X = x), or ∫ g(x) p(x) dx (Theorem 5.1.11, PDF p. 237). It is (1) again: the law of g(X) is not needed. Proof: ungrouped sum, then group by the value of X. Do not develop pushforward measures; link `random-variables`.

**The error to name:** E g(X) ≠ g(E X). Affine g is the case where they agree for every law (linearity).

**Jensen** (Durrett Theorem 1.6.2, PDF p. 37; Blitzstein Theorem 10.1.5, PDF p. 478). φ convex, E|X| and E|φ(X)| finite: φ(EX) ≤ E φ(X). Concave reverses it.

Proof idea (standard; Durrett refers to Theorem 1.5.1, p. 33): a convex function lies above a supporting line ℓ at m = EX, ℓ(x) = φ(m) + s(x − m). Take expectations: E φ(X) ≥ E ℓ(X) = φ(m) by linearity. So Jensen is linearity plus one inequality.

Equality: X a.s. constant if φ is strictly convex (Durrett exercise, p. 43, states the condition; verify wording if used).

**Worked (Durrett Fig. 1.6, PDF p. 38, Figure 1):** g(x) = x² − 3x + 3, X ∈ {1, 3} with equal probability. EX = 2, g(2) = 1, E g(X) = (1 + 3)/2 = 2.

Special cases worth listing: |EX| ≤ E|X|; (EX)² ≤ E X² (Durrett p. 37). The gap E X² − (EX)² is the variance (Durrett eq. 1.6.2, p. 41): one sentence, hand off to `variance`.

Three "transform" orders to keep apart in ML (ours): mean of losses, loss of mean prediction (ensembling), loss at mean parameters (weight averaging). Jensen orders the first two when the loss is convex in the prediction. It says nothing about the third for a network, since the loss is not convex in the weights.

## 6. Conditional expectation

**Discrete** (Blitzstein Definition 9.1.1, PDF p. 433; 9.2.1, p. 442). g(x) = E[Y | X = x] = Σ_y y P(Y = y | X = x). E[Y | X] is the random variable g(X). Separate: E[Y | X = x] is a number, E[Y | X] is a function of X.

**Tower property / law of total expectation** (Blitzstein Theorem 9.3.7, PDF pp. 444-445; Durrett eq. 4.1.5, PDF p. 220): E[E[Y | X]] = EY. Discrete proof:

Σ_x g(x) p(x) = Σ_x Σ_y y p(y|x) p(x) = Σ_y y Σ_x p(x, y) = EY.

Exchange of sums needs E|Y| < ∞ or Y ≥ 0.

**Rules used later** (stated, proofs in Durrett): linearity in Y (Theorem 4.1.9, PDF p. 218; note it applies left of the bar only, Blitzstein p. 444); take out what is known, E[h(X) Y | X] = h(X) E[Y | X] (Theorem 4.1.14, PDF p. 220); independent information does nothing (Example 4.1.4, PDF p. 216); **substitution**: X, Y independent, E|φ(X,Y)| < ∞, then E[φ(X, Y) | X] = g(X) with g(x) = E φ(x, Y) (Example 4.1.7, PDF p. 217). The last one is the tool for section 8: freeze the anchor pair, average over the others.

**[A] General definition** (Durrett PDF pp. 213-215): E[X | F] is the F-measurable Y with ∫_A Y dP = ∫_A X dP for all A ∈ F; exists by Radon-Nikodym, unique a.s. Conditioning on an event of probability zero is not defined by the discrete formula; give one sentence only (Durrett Borel paradox, p. 218).

**Best predictor** (Durrett Theorem 4.1.15, PDF p. 221; Blitzstein Theorem 9.3.9, p. 446). If E Y² < ∞, E[Y | X] minimises E(Y − h(X))² over square-integrable h(X). Proof: with m = E[Y|X], E(Y − h)² = E(Y − m)² + E(m − h)², the cross term vanishing by tower and take-out. This is the squared-loss population risk minimiser; state it in section 7 and hand estimation to `linear` and `statistical-bias-variance`.

**Example (Blitzstein Example 9.3.6, PDF p. 444):** X_i i.i.d. integrable, S = ΣX_i. By symmetry and linearity E[X_1 | S] = S/n.

## 7. Population risk

**Definition** (SSBD eqs. 3.3-3.4, PDF p. 48; Vapnik PDF pp. 2-3). Z = (X, Y) ~ D, parameters θ, loss ℓ(θ, z) ≥ 0:

R(θ) = E_{Z~D} ℓ(θ, Z),   R̂_S(θ) = (1/n) Σ ℓ(θ, z_i).

R is a number for each θ; D is unknown. R̂_S depends on the drawn sample and is random. SSBD call R the risk or true error; "population risk" is the same object.

**Unbiasedness, one line.** θ fixed **before** seeing S, each z_i with law D (independence **not** needed): E R̂_S(θ) = (1/n) Σ E ℓ(θ, z_i) = R(θ). (Ours, standard.) Independence matters for how fast the average concentrates, which is `monte-carlo`.

**Fails when θ is chosen from S.** ℓ(θ̂(S), z_i) no longer has the law of ℓ(θ̂, Z) for a fresh Z. Linearity still holds; the *law of each term* changed. Exact example (ours): two fixed classifiers each with risk 1/2, errors independent on a single example; picking the one with smaller error gives expected empirical error E min = 1/4, while each true risk is 1/2. Generally E min_θ R̂(θ) ≤ min_θ E R̂(θ) = min_θ R(θ). Size of the gap: `generalisation`.

**Which law.** R depends on D. A dataset filtered differently, or a class-balanced sampler, defines another expectation. Writing E without its law is the usual source of confusion.

**Best possible predictors are conditional expectations or functionals of the conditional law** (ours framing): R(h) = E[ E[ℓ(h(X), Y) | X] ], so h may be chosen pointwise in x. Squared loss: h(x) = E[Y | X = x] (section 6). 0-1 loss: the more probable label, the Bayes predictor (SSBD PDF p. 46).

**Gradients** [A]. Training uses ∇R = E ∇_θ ℓ. That exchange is a theorem, not notation: it needs ℓ continuously differentiable in θ for each z with an integrable bound on the derivative near θ (Durrett Theorem A.5.3, PDF p. 480). A law that itself depends on θ adds a term (`on-policy` / policy gradients). ReLU kinks are outside this statement; do not claim it covers them.

## 8. Worked example: the expected affinity loss of a two-pair batch

### What TinyCLIP averages
TinyCLIP distils a teacher by matching batch softmaxes: L = L_I2T + L_T2I = CE(A^s_I2T, A^t_I2T) + CE(A^s_T2I, A^t_T2I), with A(i, j) = exp(I_i·T_j/τ) / Σ_{k∈B} exp(I_i·T_k/τ) ([Wu et al. 2023](https://arxiv.org/pdf/2309.12314), eqs. 1-3, PDF p. 3; Figure 4). The sum over k runs over the **batch**, so the loss of image i is a function of all B pairs. It is not ℓ(θ, z_i). The matching population objective is an expectation over batches (ours):

R_B(θ) = E_{(Z_1..Z_B) ~ D^B} [ (1/B) Σ_i ℓ_i(θ; Z_1, …, Z_B) ].

CLIP's loss has the same form with identity targets ([Radford et al.](https://arxiv.org/pdf/2103.00020), Fig. 3, PDF p. 5). The paper does not write this expectation; say the formula is ours.

### Set-up (ours, a toy; not TinyCLIP's data or scores)
Two concepts a (probability 3/4) and b (1/4). A pair is (image of concept k, caption of concept k). Batch of B = 2 i.i.d. pairs. Student logit S/τ = ln 3 if image and caption share a concept, else 0. Teacher logit ln 9 or 0. Image-to-text direction only; in this symmetric toy text-to-image is equal, so TinyCLIP's sum is twice the number.

| batch | probability | teacher row | student row | affinity loss | hard (CLIP) loss |
| --- | --- | --- | --- | --- | --- |
| same concept (aa or bb) | 9/16 + 1/16 = 5/8 | (1/2, 1/2) | (1/2, 1/2) | ln 2 = 0.6931 | ln 2 = 0.6931 |
| different (ab or ba) | 3/8 | (0.9, 0.1) | (3/4, 1/4) | −0.9 ln 0.75 − 0.1 ln 0.25 = 0.3975 | ln(4/3) = 0.2877 |

Rows list (own caption, other caption).

**Expected loss.** Affinity: (5/8)(0.6931) + (3/8)(0.3975) = **0.5823**. Hard: (5/8) ln 2 + (3/8) ln(4/3) = **0.5411**.

### What it shows
1. **Linearity with total dependence.** The two row losses of a batch are equal here, so perfectly dependent, yet E[(ℓ_1 + ℓ_2)/2] = E ℓ_1 by linearity and symmetry. The dependence would change the variance, not the mean.
2. **Tower.** Condition on anchor concept and average over the other pair (substitution rule). Affinity: anchor a: (3/4)(0.6931) + (1/4)(0.3975) = 0.6192; anchor b: (1/4)(0.6931) + (3/4)(0.3975) = 0.4714; then (3/4)(0.6192) + (1/4)(0.4714) = 0.5823. Hard: 0.5918, 0.3890, giving 0.5411. A rare concept has the lower expected loss here because its batch partner usually differs.
3. **Transform order.** Own-caption probability q is 1/2 w.p. 5/8 and 3/4 w.p. 3/8, so E q = 19/32 = 0.59375. E[−ln q] = 0.5411 but −ln E q = 0.5213. Jensen, gap 0.0198. Averaging probabilities over batches and then taking the log is a different, smaller objective.
4. **Not only a softmax of averages.** The denominator is random; E[1/denominator] ≠ 1/E[denominator]. So a loss on a small batch is not a noisy version of the loss against the full dataset.
5. **R_B depends on B** (ours, exact enumeration):

| B | expected affinity loss (one direction) | expected hard loss | ln B |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 2 | 0.5823 | 0.5411 | 0.6931 |
| 3 | 0.9533 | 0.8942 | 1.0986 |
| 4 | 1.2246 | 1.1554 | 1.3863 |

Unbiasedness is relative: a mean over batches of size B estimates R_B for that B, not R_{B'} and not a dataset-wide softmax. TinyCLIP's batch is in the tens of thousands (32,768 in the supplement's settings, per the `affinity` pack; not reopened here): cite via `affinity` or omit.

[A] **Closed form and Jensen bound** (ours). Let K be the number of the other B − 1 pairs that share the anchor's concept, K ~ Bin(B − 1, π). Hard loss of the anchor = ln((3 + 3K + (B − 1 − K))/3) = ln((B + 2 + 2K)/3). ln is concave, so E[loss | anchor] ≤ ln((B + 2 + 2(B − 1)π)/3). B = 2, π = 3/4: bound 0.6061, exact 0.5918.

Sampling without replacement: each pair keeps marginal law D by symmetry, so linearity still reduces the batch mean to one row, but the joint law of the batch is not D^B, so R_B is a different number.

## 9. Variants and alternatives

| Summary of a law | Minimises | Exists when | Use |
| --- | --- | --- | --- |
| mean | E(Y − c)² (given E Y² < ∞) | E\|Y\| < ∞ | totals, squared loss, gradients |
| median | E\|Y − c\| | always | heavy tails, outliers |
| mode | P(Y ≠ c) (discrete) | a maximum exists | 0-1 loss |

Median and mode rows are standard; the `generalisation` pack notes squared loss → mean, absolute loss → median (Bishop section 1.5.5). Not reopened here. The median is not linear: the median of a sum is not the sum of medians. **Design a student would propose:** summarise a random loss by its most likely value. In section 8 the modal batch loss is ln 2, unchanged by any student scores that keep equal logits on tied batches, so it gives no signal about discriminating concepts (ours).

Also: conditional expectation (information available) versus unconditional; E under D versus under the empirical law.

## 10. Evidence and limits

This is a theory chapter; "evidence" is the exact toy above and the theorems. No experiment is claimed.

Limits:
- The integral needs a law. D for web image-caption data is a modelling fiction: the collected set is not a clean i.i.d. draw from a stated population. Say so in one sentence (our judgement).
- A mean can hide tails (St. Petersburg) and subgroups: overall risk = Σ P(group) · risk in group by the tower property, so a 1% group with error 0.5 adds only 0.005 (ours).
- Existence conditions matter for log losses and unbounded losses.
- Nothing here bounds |R̂ − R|.

Open: none is specific to this chapter.

## 11. Check yourself (answers for the finisher)

1. In section 8 with π = (1/2, 1/2), B = 2: expected hard loss? (Same concept w.p. 1/2: (ln 2 + ln(4/3))/2 = 0.4904.)
2. Expected number of anchors in a batch with at least one same-concept partner, B = 4, π = (3/4, 1/4)? (4 · [0.75(1 − 0.25³) + 0.25(1 − 0.75³)] = 4 · 0.8828 = 3.531. Linearity, indicators dependent.)
3. New setting: two models are averaged in probability space. Show the log loss of the average is at most the average of their log losses. (Jensen on −ln, convex.)
4. Why is E R̂_S(θ̂) ≤ R(θ*) for the empirical minimiser θ̂ and population minimiser θ*? (R̂(θ̂) ≤ R̂(θ*) on every sample; take expectations.)
5. Find the error: "E[loss] = loss(E[logits])." (Cross-entropy is convex in logits, so only ≥, with equality for non-random or suitably degenerate logits.)

## 12. Figures

In `public/figures/expectation/`, all `.webp` under 15 KB. Viewed at native size, not in the app at 390 px: **check `tinyclip-batch.webp` there**, its cell labels are small.

1. `jensen.webp`. Durrett Figure 1.6, PDF p. 38. *Chord point E g(X) = 2 sits above g(EX) = 1 for X ∈ {1, 3}.* Section 5.
2. `grouping.webp`. Blitzstein and Hwang Figure 4.3, PDF p. 170. *Left: outcomes, each with a value of X. Right: outcomes grouped by value; the law keeps only group weights.* Sections 3 and 4.
3. `linearity-table.webp`. Blitzstein and Hwang Figure 4.4, PDF p. 172. *Column means add whatever the pairing of rows.* Their E(X) is our EX. The table illustrates through long-run averages; the proof is the one in section 4.
4. `tinyclip-batch.webp`. Wu et al. Figure 2, PDF p. 3. *Each yellow row and blue column is normalised over the whole batch, so a row loss depends on every pair drawn.* Their N is our B. `affinity` also shows this figure.

Reuse terms of the textbook figures were not checked. Durrett and Blitzstein are copyrighted; credit in each caption.

## 13. Check script (ours)

```python
import itertools, math
L = math.log; p = .75
def soft(r):
    s = sum(map(math.exp, r)); return [math.exp(v) / s for v in r]
for B in (1, 2, 3, 4):
    hard = aff = 0
    for b in itertools.product((0, 1), repeat=B):
        pr = math.prod(p if t == 0 else 1 - p for t in b)
        for i in range(B):
            s = soft([L(3) if b[i] == b[j] else 0 for j in range(B)])
            t = soft([L(9) if b[i] == b[j] else 0 for j in range(B)])
            hard += pr * -L(s[i]) / B
            aff += pr * -sum(x * L(y) for x, y in zip(t, s)) / B
    print(B, round(aff, 4), round(hard, 4))
print(19 / 32, -L(19 / 32))
```

## 14. Sources, and what could not be verified

| Source | Local | Used for |
| --- | --- | --- |
| Durrett, PTE 5th ed. | `library/papers/durrett-pte5/paper.pdf` | theorems with conditions |
| Blitzstein and Hwang, *Introduction to Probability* ([book site](http://probabilitybook.net)) | `/mnt/data/vault/books/`, text name `introduction-to-probability-by-joseph...` | discrete proofs, figures |
| Grinstead and Snell | same folder | linearity, history |
| Shalev-Shwartz and Ben-David | `understanding-machine-learning...` | risk |
| Vapnik 1991 | `library/papers/vapnik92/paper.pdf` | risk functional |
| TinyCLIP | `library/papers/tiny/paper.pdf` | loss |
| CLIP | `clip` | loss pseudocode |
| Boyd and Vandenberghe | `bv_cvxbook` / `boyd-cvx` | Jensen history |

Not verified: 1657 date for Huygens; Jensen's original; any Lebesgue or Kolmogorov history; the Cauchy example beyond its heading; Bishop pages for the median; TinyCLIP's batch size (taken from the `affinity` pack). Blitzstein page numbers refer to the vault copy, whose edition was not checked against the book site.
