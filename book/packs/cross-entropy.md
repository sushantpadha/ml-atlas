# Source pack: `cross-entropy` (log loss, entropy, KL, maximum likelihood as projection)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard and have the finisher check it. Numbers marked ours are checked by `book/packs/cross-entropy-check.py`. Page numbers are **PDF pages** of the file named in section 13. [A] marks appendix material. log is natural unless written log_2.

## 0. Assignment

- Tier full. `src/graph.ts`: "Cross-entropy", question "How costly is it to predict distribution q when outcomes follow p?", needs `entropy`.
- Covers `entropy` and `kl` fully, `priors-map` briefly. No chapter file exists for `cross-entropy`, `entropy`, `kl` or `priors-map`, so there are no section ids, figures, interactive code or `book/exercises/cross-entropy.yaml` text to preserve (searched `src/`).
- Links already pointing here, which the text must satisfy:
  - `sequence-kd.mdx` cites `kl` for "cross-entropy is smallest when q = p".
  - `reverse-kl.mdx` cites `kl` for "KL is the excess expected log loss".
  - `naive-bayes.mdx` cites `priors-map` for "adding one to every count is a belief; priors treated in general".
- Neighbours: `logistic` owns calibration and binary proper scoring rules. `softmax` owns logits, p − t, label smoothing, maximum entropy. `ridge` owns the Gaussian prior. `reverse-kl` owns constrained fits. `mle` owns consistency, Fisher information, efficiency, sandwich variance. `gpt` states the chain rule over tokens and links here.

## 1. The entry, corrected

**Essence** (unchanged in substance). The log loss charges a forecast q the amount −log q(x) when x occurs. Its mean under p is H(p) + KL(p‖q), so minimising it over a family finds the member closest to p in KL, *when a minimiser exists*, and no q goes below H(p).

**Question.** The student can fit a line by squared error, but cannot say what loss a predicted distribution deserves, or what a fitted model estimates when the family is wrong.

**Main result.** p a distribution on a countable set 𝒳 with H(p) finite, q any distribution on 𝒳:

E_p[−log q(X)] = H(p) + KL(p‖q) ≥ H(p), equality iff q = p.

It is +∞ if q(x) = 0 < p(x) for some x.

**Corrections to the entry.**
1. "Honesty and locality lead to the logarithm" needs **three or more outcomes** and **strict** propriety (or "up to a non-negative factor"): a constant score is proper and local.
2. "Maximum likelihood is KL projection with p the empirical distribution" holds for **discrete** outcomes. For a density model, KL(empirical ‖ q) is not finite (the empirical measure has no density). Say: maximum likelihood minimises the empirical cross-entropy −(1/n)Σ log q(x_i), whose expectation is E_p[−log q], which equals a constant plus KL(p‖q) when p has a density and the integrals exist. Murphy eqs. 6.42-6.44 (PDF p. 246) and Bishop eq. 1.119 (PDF p. 77, which also drops a 1/N) write this loosely.
3. The minimiser over a family need not exist or be unique (separable logistic data: see `logistic`).

**Core statement (suggested).**
> **The log loss.** Charging −log q(x) for the outcome that occurs costs H(p) + KL(p‖q) on average, so the cheapest honest report is q = p, and fitting a model by this loss projects the truth onto the model in KL.

## 2. Introduction and history

Starting point: squared error fits a number. A model that outputs a distribution needs a loss on (distribution, observed outcome). Three questions: which loss rewards reporting the true probabilities; how low it can go; what is fitted when the model is wrong.

Dated facts with credit:

- **1948, Shannon**, "A mathematical theory of communication": entropy H = −K Σ p_i log p_i as the only measure satisfying three axioms (Theorem 2, PDF p. 11) and as the limit of lossless coding (Theorem 9, PDF p. 16). He notes the form is that of entropy in statistical mechanics, Boltzmann's H (PDF p. 11). [Paper](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf).
- **1950, Brier**: the quadratic score for weather forecasts (via [Gneiting and Raftery](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf), PDF p. 5; Brier not opened).
- **1951, Kullback and Leibler**: the relative entropy, "Kullback-Leibler divergence" (via Bishop, PDF p. 75; not opened).
- **1952, Good**, "Rational decisions": the logarithmic score. Gneiting and Raftery say the rule "dates back at least to Good (1952)" (PDF p. 5). Good not opened.
- **1956, McCarthy**, and **1971, Savage**: proper scoring rules as (super)gradients of convex or concave functions (via [Dawid, Lauritzen and Parry](https://arxiv.org/pdf/1104.2224), PDF p. 3, and Gneiting and Raftery, PDF p. 4).
- **1979, Bernardo**: under regularity conditions the only proper local score is the logarithmic one (via Gneiting and Raftery, PDF p. 8; not opened).
- **2007, Gneiting and Raftery**: the survey of proper scoring rules.
- **2012**: Parry, Dawid and Lauritzen show that allowing derivatives of the density at the outcome opens further local proper rules.

Likelihood itself (Fisher) belongs to `mle`: link, do not retell. Credit for the *name* "cross-entropy" was not traced. Do not state who coined it. Some authors (Shore and Johnson's "minimum cross-entropy" tradition, not opened) use it for KL itself; if mentioned at all, say only that usage varies and that here H(p, q) = H(p) + KL(p‖q).

Do not write "first" for Good.

**Questions the chapter answers**: which score; what floor; what excess; what a fitted model estimates; which direction of KL; what happens with few samples.

## 3. Scoring a probabilistic forecast

### Definitions
Outcomes x in a finite or countable set 𝒳, truth p, forecast q. A loss S(x, q) is charged when x occurs. Expected loss S(p, q) = Σ_x p(x) S(x, q). S is **proper** if S(p, p) ≤ S(p, q) for all q, **strictly proper** if equality only at q = p. (Gneiting and Raftery use rewards to be maximised, PDF p. 5; we use losses.) S is **local** if S(x, q) depends on q only through q(x): S(x, q) = s_x(q(x)).

Separate: propriety is a property of the loss under the *expected* value. It does not say a fitted model is calibrated (`logistic`).

### The natural first proposal fails
Reward q(x), the **linear score**. Expected reward Σ p(x) q(x) is linear in q, so its maximum over the simplex puts all mass on the most likely outcome (ours, one line). The linear score rewards overconfidence. Gneiting and Raftery give the density version: a narrow uniform forecast beats the true standard Gaussian (PDF p. 8).

**Worked example (ours).** p = (0.5, 0.3, 0.2), three outcomes.

| forecast q | linear reward (higher better) | Brier loss | log loss (nats) |
| --- | --- | --- | --- |
| (0.5, 0.3, 0.2), honest | 0.38 | 0.62 | 1.0297 |
| (0.7, 0.2, 0.1) | 0.43 | 0.68 | 1.1217 |
| (1, 0, 0) | 0.50 | 1.00 | ∞ |

Hand check for the linear column: 0.5·0.5 + 0.3·0.3 + 0.2·0.2 = 0.38 against 0.5 for certainty in outcome 1. It shows that the linear score pays for lying, and the other two do not.

### Brier is proper but not local
Brier loss Σ_k (1[k = x] − q_k)². Expectation (ours): ‖q − p‖² + 1 − ‖p‖², so strictly proper. With three or more outcomes it depends on how the mass not on x is split, so it is not local. Gneiting and Raftery Example 1 (PDF p. 5). Figure 1 compares it with the log score.

### Theorem (locality forces the logarithm)
**Setting.** |𝒳| ≥ 3, forecasts with all q(x) > 0, finite losses S(x, q) = s_x(q(x)).
**Statement.** S is proper iff s_x(v) = a_x − λ log v with constants a_x and one λ ≥ 0. It is strictly proper iff λ > 0. No continuity or differentiability is assumed.

**Sources.** Bernardo (1979) proved it "assuming regularity conditions" (Gneiting and Raftery, PDF p. 8). [Dawid, Lauritzen and Parry 2012](https://arxiv.org/pdf/1104.2224), section 3.2, PDF p. 6: for #𝒳 > 2 a rule of this form is proper, and then strictly, iff S = a(x) − λ ln p_x with λ > 0, citing Bernardo. Their parenthesis "proper (and is then strictly proper)" leaves out the constant score λ = 0, which is proper but not strictly. [Parry, Dawid and Lauritzen 2012](https://arxiv.org/pdf/1101.5011), PDF p. 4: the log score is essentially the only rule of the form ξ{x, q(x)} for densities.

**Two outcomes: empty.** q(other) = 1 − q(x), so *every* binary score is local, Brier included. The family of binary proper rules is large (`logistic`).

**Proof [A] (ours, standard argument; no regularity-free proof was found in the sources opened).** Sufficiency is the main result of section 5. Necessity: write f = s_1, g = s_2. Take p and q = p except q_1 = p_1 + h, q_2 = p_2 − h; this is possible with p_1 + p_2 < 1 because a third outcome holds the rest. Let Δf = f(p_1 + h) − f(p_1), Δg = g(p_2 − h) − g(p_2).

- Truth p, quoting q does not help: p_1 Δf + p_2 Δg ≥ 0. (A)
- Truth q, quoting p does not help: q_1 Δf + q_2 Δg ≤ 0. (B)
- (B) − (A): h(Δf − Δg) ≤ 0.

*Monotone.* For h > 0, Δf ≤ Δg. In (A) this gives (p_1 + p_2)Δg ≥ 0, so Δg ≥ 0; in (B) it gives (q_1 + q_2)Δf ≤ 0, so Δf ≤ 0. Hence f and g are non-increasing, and the same holds for every s_x.

*Derivative.* (A) and (B) give Δf between −(p_2/p_1)Δg and −(q_2/q_1)Δg. A monotone function is differentiable almost everywhere (Lebesgue), so for any p_1 pick p_2 < 1 − p_1 where g is differentiable. Divide by h and let h → 0 from either side: both bounds tend to (p_2/p_1) g′(p_2). So f is differentiable at **every** p_1, and p_1 f′(p_1) = p_2 g′(p_2).

*Constant.* This holds for all positive p_1, p_2 with p_1 + p_2 < 1. For two values p_1, p_1′ pick p_2 smaller than both 1 − p_1 and 1 − p_1′: both products equal p_2 g′(p_2). So v f′(v) is one constant −λ on (0, 1), equal for every outcome. Integrate. λ ≥ 0 by monotonicity. ∎

Where three outcomes are used: the third absorbs 1 − p_1 − p_2, so p_2 can vary freely against p_1. With two, p_2 = 1 − p_1 is forced and the constancy step fails. For countably infinite 𝒳, apply the argument to forecasts and truths on finitely many points.

The check script tests the converse: over 100,000 random pairs the log score never pays for lying, while the local scores −q(x) and (1 − q(x))² do (by up to 0.15 and 0.03).

### Densities and derivatives [A]
For densities the pointwise version needs Bernardo's regularity. If S may also use derivatives of the density at x, other proper local rules exist for every even order, none for odd (Parry et al., abstract, PDF p. 1). The order-2 example is Hyvärinen's score Δ ln q + ½|∇ ln q|² (PDF p. 5), which needs no normalising constant and underlies score matching. So "local" means "value only" in this theorem. Discrete analogues with neighbourhoods give pseudo-likelihood (Dawid et al., PDF p. 10).

## 4. Entropy as the least expected cost

H(p) = −Σ p(x) log p(x), with 0 log 0 = 0 (Bishop, PDF p. 69). log_2 gives bits, ln gives nats, one nat = 1/ln 2 ≈ 1.4427 bits. 0 ≤ H ≤ log |𝒳|, the lower end iff p is a point mass, the upper iff uniform (Shannon, PDF p. 11; Murphy Corollary 6.2.1, PDF p. 245). Figure 2.

### Code lengths
A binary **prefix code** gives each x a bit string of length ℓ(x), none a prefix of another, so a concatenation decodes uniquely.

**Kraft's inequality.** Σ 2^{−ℓ(x)} ≤ 1, and any integer lengths satisfying it are realised by a prefix code. It holds more generally for uniquely decodable codes (Kraft-McMillan; [Duchi, lecture notes](https://web.stanford.edu/class/stats311/lecture-notes.pdf), Theorem 2.4.2, PDF pp. 36-37; Shalev-Shwartz and Ben-David, Lemma 7.6, PDF p. 90). Proof idea for prefix codes: the codeword of length ℓ owns a fraction 2^{−ℓ} of all infinite bit strings, and the sets are disjoint.

**Theorem.** The best expected length L* satisfies H_2(p) ≤ L* < H_2(p) + 1 (Duchi, Theorem 2.4.3, PDF pp. 37-38; he writes ≤ H + 1).

**Proof (ours presentation of the standard one; it reuses the main result).** Let Z = Σ 2^{−ℓ} ≤ 1 and r(x) = 2^{−ℓ(x)}/Z, a distribution. Then E_p ℓ = H_2(p) + KL_2(p‖r) − log_2 Z ≥ H_2(p). Upper bound: ℓ(x) = ⌈−log_2 p(x)⌉ satisfies Kraft and exceeds −log_2 p(x) by less than 1.

So a code is a forecast r, and its excess length is a KL divergence plus the waste from Z < 1.

**Worked example (Bishop, after Cover and Thomas, PDF p. 70).** Eight states with probabilities (1/2, 1/4, 1/8, 1/16, 1/64 ×4) and codewords 0, 10, 110, 1110, 111100, 111101, 111110, 111111: average length 2 bits = entropy, against 3 bits for a fixed-length code.

**Non-dyadic (ours).** p = (0.5, 0.3, 0.2): H_2 = 1.4855 bits. Shannon lengths (1, 2, 3) average 1.7 (Kraft sum 0.875); Huffman lengths (1, 2, 2) average 1.5.

### Blocks and arithmetic coding
Coding blocks of N symbols shrinks the overhead to under 1/N bit per symbol (Shannon's second proof, PDF p. 17). **Arithmetic coding** turns any sequential model ρ(x_i | x_{<i}) into a code of length about −log_2 ρ(x_{1:n}), at most ⌈−log_2 ρ⌉ + 1 bits at infinite precision ([Delétang et al.](https://arxiv.org/pdf/2309.10668), PDF p. 3; the paper prints "−⌈log ρ⌉ + 1", a misplaced sign). Figure 3: ρ(AIXI) = 0.45·0.6·0.35·0.2 = 0.0189, ideal 5.73 bits, output 7 bits = ⌈5.73⌉ + 1 (ours arithmetic).

## 5. The decomposition and Gibbs' inequality (main result)

**KL divergence.** KL(p‖q) = Σ p(x) log (p(x)/q(x)), +∞ if q(x) = 0 < p(x), terms with p(x) = 0 are 0. **Cross-entropy** H(p, q) = −Σ p(x) log q(x).

**Theorem.** H(p) < ∞ ⇒ H(p, q) = H(p) + KL(p‖q), KL(p‖q) ≥ 0, equality iff q = p.

**Proof.** Add and subtract log p(x) inside the sum: the identity. For the sign use log u ≤ u − 1, equality only at u = 1. With A = {p > 0}:

−KL = Σ_A p log(q/p) ≤ Σ_A p (q/p − 1) = q(A) − 1 ≤ 0.

Equality needs q = p on A and q(A) = 1, so q = p. ∎ The same bound shows the negative terms of the KL sum are summable, so the sum is well defined in [0, ∞]. The inequality also holds for Σq ≤ 1, which section 4 used.

Second proof: Jensen on the concave log (Murphy Theorem 6.2.1, PDF p. 245; Bishop eq. 1.118, PDF p. 76). The inequality is often called Gibbs' inequality or the information inequality (Murphy uses the second name). Shalev-Shwartz and Ben-David eq. 24.5 (PDF p. 345) writes the decomposition as the true risk of log loss.

**Reading.** The floor H(p) is a property of the data. The excess KL is the part a better forecast removes. A loss value alone does not say how much of it is excess, since H(p) is unknown.

**KL is not a distance.** Not symmetric, no triangle inequality (Murphy, PDF p. 243).

**Worked example (ours).** p = (1/2, 1/4, 1/4), q = (1/8, 1/8, 3/4).

- H(p) = ½·1 + ¼·2 + ¼·2 = 1.5 bits (1.0397 nats).
- H(p, q) = ½·3 + ¼·3 + ¼·log_2(4/3) = 2.3538 bits (1.6315 nats).
- KL(p‖q) = 0.8538 bits (0.5918 nats) = 1.25 ln 2 − 0.25 ln 3.
- Reversed: KL(q‖p) = 0.8137 bits (0.5640 nats), a different number.

**Infinite dictionaries.** KL(p‖q) may be infinite with full support (both countable); the theorem still holds. [A]

## 6. Maximum likelihood as KL projection

Data x_1..x_n i.i.d. from p, family {q_θ}. Negative log likelihood −Σ log q_θ(x_i) (Murphy eqs. 4.3-4.7, PDF p. 138; SSBD eq. 24.4, PDF p. 345).

**Proposition (discrete outcomes).** With p̂ the empirical frequencies, −(1/n) Σ_i log q_θ(x_i) = H(p̂) + KL(p̂‖q_θ). So the maximum likelihood estimate is the KL projection of p̂ onto the family (Murphy eqs. 4.11-4.15, PDF p. 139). Proof: group equal outcomes and apply section 5.

**Population.** For each fixed θ the left side tends to H(p, q_θ) by the law of large numbers. That the *minimisers* converge needs uniform convergence, which `mle` proves. Link.

**The whole simplex.** With no restriction the unique minimiser is q = p̂ (section 5): the fitted probabilities are the observed frequencies.

**Gaussian noise gives squared error.** q(y|x) = N(f_θ(x), σ²) with σ fixed: −log q = (y − f_θ(x))²/(2σ²) + ½ log(2πσ²). Minimising over θ is least squares (see also SSBD, PDF p. 344, for the Gaussian likelihood). Keep "σ fixed": if σ depends on x the errors are weighted by 1/σ(x)².

**Bernoulli gives the logistic loss.** q(1|x) = σ(s), −log q = −y log σ(s) − (1−y) log(1 − σ(s)). Gradient and properties: `logistic`. K classes: `softmax`.

**Worked example, misspecified (ours; use this as the running example).** Three outcomes, family q_θ = (θ², 2θ(1−θ), (1−θ)²), the Hardy-Weinberg proportions of two alleles. Counts (6, 1, 3), so p̂ = (0.6, 0.1, 0.3), too few middle outcomes for any θ.

- log likelihood = (2n_1 + n_2) log θ + (n_2 + 2n_3) log(1−θ) + const, so θ̂ = (2·6 + 1)/20 = 0.65.
- q = (0.4225, 0.455, 0.1225).
- H(p̂) = 0.8979, H(p̂, q) = 1.2256, KL = 0.3276 nats.

It shows the floor is not reached: the best member is still 0.33 nats above it, and no amount of fitting within the family removes that.

## 7. Conditional models and misspecification

Inputs X ~ p(x), labels from p(y|x). Applying section 5 at each x and averaging (ours; SSBD and Murphy state the unconditional and conditional forms, PDF pp. 139-140, 345):

E[−log q_θ(Y|X)] = H(Y|X) + E_X KL(p(·|X) ‖ q_θ(·|X)).

(Finite label set.) Consequences:

1. Over all conditional distributions the minimiser is p(y|x) for p(x)-almost every x. Where no input mass falls, the loss says nothing.
2. Over a family, the population minimiser is the KL-closest member, **weighted by p(x)**, not the truth. Change the input distribution and the fit changes when the model is wrong (worked case in `logistic`).
3. The floor H(Y|X) is label noise given these features.
4. Over sequences, the chain rule splits KL into a sum of conditional KLs, one per position (`gpt` states it, two lines there).

Name "misspecified" at the definition: no θ has q_θ = p. Variance of the estimator under misspecification (sandwich) is `mle`.

## 8. Direction and support of KL

Maximum likelihood minimises the **forward** KL, KL(p‖q), expectation under the data. The **reverse** KL(q‖p) takes expectation under the model.

- Forward is infinite if q = 0 where p > 0: "zero-avoiding", "mode-covering", moment projection (Murphy, PDF p. 246).
- Reverse is infinite if q > 0 where p = 0: "zero-forcing", "mode-seeking", information projection (PDF pp. 246-247). Figure 4.
- These are tendencies for a restricted family. With an unrestricted family both give q = p.
- For an exponential family the forward projection matches the expected sufficient statistics (the reason for "moment projection"). `softmax` proves this for its case.

**Example (ours, same family).** With p = (0.6, 0.1, 0.3): forward gives θ = 0.65, q = (0.42, 0.46, 0.12). Reverse gives θ ≈ 0.876, q = (0.77, 0.22, 0.02) (numerical; reverse KL 0.312, forward KL there 0.666). The reverse fit abandons the third outcome to sit on the largest. One local minimum in this case: do not claim two modes.

Which to use: forward when you have samples from p (it needs only samples); reverse when you can evaluate p up to a constant and sample q (variational inference, distillation on model samples). Constrained fits: `reverse-kl`.

## 9. Finite samples and priors

### Optimism and zeros
- **Zeros.** The unrestricted estimate gives probability 0 to unseen outcomes, and the expected test loss is then infinite. Murphy calls it the zero-count problem (PDF p. 152).
- **Training loss is optimistic** (ours, one line). min_θ of an average is on average at most the minimum of the average: E[min_θ L̂(θ)] ≤ min_θ E[L̂(θ)] = min_θ H(p, q_θ). In particular E[H(p̂)] ≤ H(p): the plug-in entropy estimate is biased downward. So training loss is not an estimate of H(p).

### MAP
Posterior ∝ likelihood × prior. The **maximum a posteriori** estimate minimises −Σ log q_θ(x_i) − log π(θ): log loss plus a penalty (Murphy eqs. 4.89-4.92, PDF p. 151). With a flat prior it is maximum likelihood (PDF p. 139).

- The penalty does not grow with n, so its share of the average loss is O(1/n).
- **Categorical with Dirichlet(α) prior, α_k ≥ 1** (ours; Murphy gives the Beta case): q_k = (n_k + α_k − 1)/(n + Σα − K). Proof: the objective is Σ (n_k + α_k − 1) log q_k, a cross-entropy from the normalised pseudo-counts, so section 5 gives the answer.
- α_k = 2 is **add-one smoothing** (Murphy eq. 4.96, PDF p. 152), which `naive-bayes` uses.
- Gaussian prior on weights gives the squared-norm penalty: `ridge`.

**Example (ours).** Counts (3, 1, 0). ML (0.75, 0.25, 0); MAP with α = 2: (4/7, 2/7, 1/7) = (0.571, 0.286, 0.143). If the truth is (0.5, 0.3, 0.2): ML has infinite expected loss, MAP 1.0448 nats, floor 1.0297.

**Limit of MAP (ours; classical).** A mode depends on the parameterisation. For a Beta(a, b) posterior in θ the mode is (a−1)/(a+b−2); written in the logit φ = log θ/(1−θ), the density gains the factor θ(1−θ) and the mode maps to θ = a/(a+b). MAP is not the Bayesian predictive either, which averages over the posterior.

## 10. Evidence

### Compression as a test of log loss
[Delétang et al., ICLR 2024](https://arxiv.org/pdf/2309.10668), arithmetic coding with language models. Compressed size is roughly the log loss (PDF p. 7, Fig. 2 caption). Table 1 (PDF p. 6), compressed/raw size in percent, 1 GB datasets:

| compressor | enwik9 | ImageNet patches | LibriSpeech |
| --- | --- | --- | --- |
| gzip, unchunked | 32.3 | 70.7 | 36.4 |
| LZMA2, unchunked | 23.0 | 57.9 | 29.9 |
| Chinchilla 70B, 2048-byte chunks | 8.3 | 48.0 | 21.0 |
| Chinchilla 70B, with parameters counted | 14,008.3 | 14,048.0 | 14,021.0 |

- For: a model trained on log loss is a strong compressor, beyond its training domain (on enwik9 8.3% against 23.0%).
- Against a naive reading: counting the model's own size, large models lose badly on 1 GB (PDF pp. 5-6). There is an optimal model size that grows with the data (Fig. 2, PDF p. 7; figure 5 here).
- Chunked and unchunked classical rates differ (gzip enwik9 48.1 against 32.3), so say which is compared. The abstract quotes 43.4% (ImageNet) and 16.4% (LibriSpeech) for Chinchilla 70B, which differ from the Table 1 values 48.0 and 21.0 (PDF pp. 1, 6). **Cite Table 1 and do not quote the abstract's two numbers.** Reason for the gap not established.

### Perplexity
exp(mean log loss per token) (bits: 2^{H_2}, same number; Murphy eqs. 6.19-6.23, PDF pp. 241-242). Uniform over K gives K. It cannot go below exp of the entropy rate (PDF p. 242, stated there for H(p*)). Depends on tokenisation. Agrees with the `gpt` pack. Example (ours, section 5 pair): perplexity of q on p is 5.11, floor 2.83.

### Squared loss as rival
[Hui and Belkin, ICLR 2021](https://arxiv.org/pdf/2006.07322).

- 28 model/dataset tasks; square loss **better or equal** in accuracy in 22 (PDF p. 2).
- NLP: 12 of 14 better or equal (PDF p. 4). ASR: better in 7 of 8, one of them a tie (PDF p. 5). Librispeech VGG+BLSTM word error 9.8% against 10.6% for cross-entropy (Table 5, PDF p. 6).
- Vision: mostly level; EfficientNet on ImageNet 74.6% against 77.0% for cross-entropy (Table 7, PDF p. 6).
- Conditions: results average 5 seeds; square loss is applied **without softmax** (PDF p. 8), with a retuned learning rate; for 42 or more classes it is **rescaled** by two extra constants k, M (ImageNet and Librispeech k = 15, M = 30; PDF p. 8). Report the rescaling with the count.
- Convergence can be slower with many classes (PDF pp. 7-8; figure 6).
- What it does and does not show: the metric is accuracy or error rate, not log loss or calibration (the authors put calibration outside their scope, PDF p. 3). Outputs without softmax are not probabilities, so the propriety theorem is neither tested nor contradicted. It shows that the best loss for *classification error* is not decided by the theory here.

## 11. Variants and alternatives

| loss on a forecast | strictly proper | local (K ≥ 3) | bounded | use when |
| --- | --- | --- | --- | --- |
| log | yes | yes | no | probabilities matter; compression; likelihood |
| Brier (quadratic) | yes | no | yes | one confident error must not dominate |
| spherical | yes | no | yes | same, rarely used |
| zero-one on the mode | no (proper) | no | yes | only the decision matters, as an evaluation metric |
| linear | no | yes | yes | never for eliciting probabilities |

Sources: Gneiting and Raftery, Examples 1-4 (PDF p. 5) and linear score (PDF p. 8). Murphy recommends Brier as the less sensitive alternative (PDF p. 209). Note Gneiting and Raftery call zero-one proper, not strictly. Figure 1 shows Brier and log for two outcomes.

"Tempered" bounded versions of cross-entropy for noisy labels exist (Murphy, PDF pp. 391-393); they give up propriety in general (ours inference; do not state it as sourced). Label smoothing: `softmax`.

## 12. Limits

- **Unbounded loss.** One outcome given probability near 0 dominates the mean. Selten argued unboundedness entails unacceptable value judgements (via Gneiting and Raftery, PDF p. 5).
- **Sensitivity to rare events** (Murphy, PDF p. 209).
- **Label noise.** Propriety means the minimiser is the distribution of the *observed* labels, noise included. With symmetric flips of rate ε the target is (1−ε) p + ε/K (ours).
- **Distance blindness.** A local score gives no credit for mass near the outcome (Gneiting and Raftery, PDF p. 8; CRPS does, PDF p. 9). [A]
- **Densities.** Differential entropy h(p) = −∫ p log p can be negative: uniform on (0, a) gives log a (Murphy, PDF p. 242); Gaussian ½ log(2πeσ²), negative for σ² < 1/(2πe) (Bishop, PDF p. 74). So the loss has no floor at zero and changes with units. KL is unchanged by an invertible change of variables, since the Jacobians cancel (ours, standard).
- **Discrete data scored with densities** rewards spikes (Gneiting and Raftery, PDF p. 8); unbounded mixture likelihoods are `mle`.
- Likely mistakes to guard against: calling KL a distance; calling training loss an estimate of H(p); mixing bits and nats; writing KL(empirical ‖ density); saying locality forces the log for two outcomes; saying log loss guarantees calibration.

**Open for the reader** (no claim of research openness intended): when the model is wrong, which projection is right depends on the use, and the experiments above do not settle which training loss gives the lowest classification error.

**Check yourself seeds (ours).**
1. A forecaster is paid log q(x) + c_x. Show honesty is still optimal. Now paid q(x)^{1/2}: what do they report? (Lagrange: q ∝ p². So not proper.)
2. Fit q_θ of section 6 to counts (4, 2, 4). (θ̂ = 0.5, KL = 0.1927 nats; check: H(p̂) = 1.0549, H(p̂, q) = 1.8 ln 2 = 1.2477.)
3. A model's test loss is 2.1 nats and a second model's is 1.9. What can you say about their KLs? (The difference 0.2 equals the difference in KL; neither KL is known.)

## Appendix material

- **A. Proof of the locality theorem** (section 3).
- **B. Differential entropy**: above in section 12. Maximum entropy under fixed mean and variance is the Gaussian (Bishop, PDF p. 74); discrete form by quantisation H_Δ ≈ h − log Δ (Bishop, PDF pp. 72-73).
- **C. Shannon's axioms.** H continuous; for equal probabilities increasing in n; a choice broken into successive choices adds as the weighted sum (PDF p. 10). Then H = −K Σ p log p (Theorem 2, PDF p. 11). Proof (PDF pp. 28-29): A(n) = H of n equal options satisfies A(s^m) = m A(s), so A(n) = K log n by monotonicity; rational probabilities follow by grouping equal options; continuity gives the rest. Shannon calls the theorem "in no way necessary for the present theory" (PDF p. 11).
- **D. Mutual information** I(X;Y) = KL(p(x,y) ‖ p(x)p(y)) ≥ 0, zero iff independent (Murphy, PDF p. 247; Bishop, PDF p. 77). I = H(Y) − H(Y|X), so conditioning lowers entropy on average, though not for every value of X (Murphy, PDF p. 241; Shannon, PDF p. 12). Chain rule H(X,Y) = H(X) + H(Y|X) (Shannon, PDF p. 12).

## Figures

In `public/figures/cross-entropy/`. Rescaled and checked at 390 px wide.

1. `gneiting-brier-log.webp` (section 3). "Two proper scores for a yes/no event, as rewards. Top: expected reward of the honest forecast. Bottom: reward against the forecast p when the event occurs (solid) and does not (dashed). The logarithmic reward is unbounded below. Gneiting and Raftery 2007, part of figure 2." Note to text: they plot rewards, negate for our losses; their p is our q.
2. `shannon-binary-entropy.webp` (section 4). "Entropy in bits of a two-outcome variable against p: zero at certainty, one bit at p = 1/2. Shannon 1948, figure 7."
3. `deletang-arithmetic-coding.webp` (section 4). "Arithmetic coding of AIXI: each symbol narrows the interval by its model probability (blue), and the output bits name a binary interval inside the last one. Read the four panels left to right, top row first. Deletang et al., figure 1, rearranged."
4. `murphy-forward-reverse.webp` (section 8). "A one-peak Gaussian q (red) fitted to a two-peak p (blue). (a) Forward KL covers both. (b, c) Reverse KL has two solutions, each on one peak. Murphy, Probabilistic Machine Learning, figure 6.3 (CC-BY-NC-ND), adapted there from Bishop." Cropped panels only.
5. `deletang-model-size.webp` (section 10). "Compressed size plus model size, relative to raw size, against model size. Each dataset size (enwik7, 8, 9) has its own best model, larger for more data. Deletang et al., figure 2."
6. `hui-belkin-librispeech.webp` (section 10 or 11). "Acoustic-model accuracy by epoch on Librispeech (1000 classes, rescaled square loss): square loss rises more slowly and needs more epochs than cross-entropy. Hui and Belkin, figure 2(b)." Accuracy here is the classifier's, not word error.

## 13. Sources opened

| id (`library/papers/`) | link | pages used (PDF) |
| --- | --- | --- |
| `gneiting07` | https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf | 4, 5, 7-9 |
| `dawid-local` | https://arxiv.org/pdf/1104.2224 | 1-6, 10 |
| `parry12` | https://arxiv.org/pdf/1101.5011 | 1-7 |
| `shannon48` | https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf (link not checked against the local copy) | 10-12, 16-17, 28-29 |
| `deletang23` | https://arxiv.org/pdf/2309.10668 | 1-8 |
| `hui-belkin` | https://arxiv.org/pdf/2006.07322 | 1-8 |
| `pml-book` | https://probml.github.io/pml-book/book1.html | 138-139, 151-152, 208-209, 239-247; 391-393 by search only |
| `bishop-web` | https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf | 69-77 |
| `stats311` | https://web.stanford.edu/class/stats311/lecture-notes.pdf | 36-39 |
| `understanding-...` (SSBD) | https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf | 90 (search), 344-345 |

## 14. Not opened or not verified

- Bernardo 1979 ([Annals of Statistics 7:686](https://doi.org/10.1214/aos/1176344689)): the publisher returned a web page instead of the PDF. Its exact regularity conditions are unknown here. The theorem above does not depend on them for discrete outcomes.
- Good 1952, Kullback and Leibler 1951, Brier 1950, McCarthy 1956, Savage 1971, Selten 1998, White 1982, Kraft 1949, McMillan 1956: cited through the sources named.
- Origin of the name "cross-entropy".
- `library/papers/aldrich-fisher/paper.pdf` is a broken PDF (`pdftotext` fails); not needed here, `mle` may care.
- The Delétang abstract/table discrepancy in section 10.
- Web links for Shannon, Murphy, Bishop, Duchi and SSBD are the usual public addresses and were not fetched.

## Textbook pages from the old plan

PDF pages, as printed by `tools/sources.py page`.

- Shalev-Shwartz and Ben-David, section 24.1.2, p. 345: the decomposition as true risk.
