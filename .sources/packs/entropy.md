# Source pack: `entropy` (expected self-information, units, extremes, conditioning, chain rule)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard and have the finisher check it. Numbers marked ours are checked by `.sources/packs/entropy-check.py`. Page numbers are **PDF pages** of the files in section 14. [A] marks appendix material. ln is natural, log_2 is binary, and H without a subscript is in nats.

## 0. Assignment

- Tier **full**, on route. `src/graph.ts`: needs `random-variables`, `expectation`; question "How much uncertainty does a probability distribution contain?"; idea "Entropy is the expected negative log probability of an outcome."
- No `book/chapters/entropy.mdx`, so there are no section ids, interactive code or old examples to preserve. `src/graph.ts` also links `tokenisers` -> `entropy` ("The cost of a cut is the sum of negative log probabilities of its pieces") and `soft-labels` needs `entropy`. `reverse-kl.mdx` has a section with `id="entropy"`, which is unrelated to this chapter.
- **Conflict to settle (coordinator).** `book/chapter-plans/entropy.md` says `cross-entropy` covers `entropy` "fully", and `.sources/packs/cross-entropy.md` section 4 holds the coding theorem. This pack follows the later assignment: `entropy` has its own chapter.
- **Owns:** self-information and its expectation, bits and nats, the convention 0 log 0, extremes and concavity, joint and conditional entropy, the chain rule, entropy per symbol of a sequence, estimation of H from samples (the bias only), Shannon's axioms.
- **Leaves:** to `cross-entropy`: scoring a forecast q, H(p, q), the decomposition H(p) + KL, maximum likelihood, code lengths and Kraft's inequality, arithmetic coding, perplexity, differential entropy. To `kl`: divergence. To `softmax`: maximum entropy under moment constraints. To `infonce`: mutual information bounds. Each gets one sentence and a `<Link>`.
- Frame: a full chapter, but aim near 4,000 words, since the hard neighbouring material lives elsewhere.

## 1. The entry (proposed)

**Essence.** The self-information of an outcome is -log of its probability, and entropy is its expectation under the same law. It is zero exactly for a certain outcome, at most the log of the number of outcomes, and splits along the factorisation p(x, y) = p(x) p(y | x).

**Core statement.**
> **Entropy.** H(X) = E[-log p(X)]: the average surprise of X, measured with its own law. It obeys H(X, Y) = H(X) + H(Y | X), so uncertainty is paid one conditional step at a time.

**Question.** The student can average a numerical random variable, but has no number for how spread a law is over outcomes that carry no numbers (tokens, classes, captions). Variance needs values and a distance. Entropy uses only the probabilities.

**Main result.** For X on a countable set, with values in [0, ∞]: (i) H(X) >= 0, zero iff X is almost surely constant; (ii) on K outcomes H(X) <= ln K, equality iff uniform; (iii) H(X, Y) = H(X) + H(Y | X); (iv) if H(Y) < ∞, H(Y | X) <= H(Y), equality iff independent.

**Sections.**
1. Introduction and history: from the number of messages to the average of -log p.
2. Self-information: additivity over independent events forces the logarithm; units.
3. Entropy of a random variable: definition, 0 log 0, binary entropy, infinite entropy.
4. Extremes and concavity.
5. Joint and conditional entropy, the chain rule.
6. Conditioning: what holds on average and fails for one value.
7. Worked example: the teacher target of a two-pair TinyCLIP batch.
8. Entropy per symbol of a sequence; Shannon's guessing experiment.
9. Estimating entropy from samples.
10. Variants; limits; check yourself.
- Appendices: Shannon's uniqueness theorem; counting sequences (method of types).

**Abstract must state the limit:** H depends only on the list of probabilities, not on what the outcomes mean or how far apart they are, and it cannot be read off a small sample.

## 2. Introduction and history

Start: with K equally likely messages, naming one takes log_2 K yes/no answers, and two independent choices take log K1 + log K2. Unequal probabilities break the count: which message was chosen matters.

- **1928, Hartley**, "Transmission of Information", BSTJ 7:535: a quantitative measure "based on physical as contrasted with psychological considerations" (PDF p. 1), namely the logarithm of the number of possible symbol sequences (PDF p. 6, OCR text). [Scan](https://monoskop.org/images/a/a6/Hartley_Ralph_VL_1928_Transmission_of_Information.pdf). Equiprobable choices only, as framed there.
- **Statistical mechanics, 19th century**: the same expression is the entropy of Boltzmann and Gibbs ([Csiszar 2008](https://doi.org/10.3390/e10030261), PDF p. 2; [Polyanskiy and Wu](https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf), section 1.3, PDF pp. 39-40). Shannon notes the resemblance to Boltzmann's H ([Shannon 1948](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), PDF p. 11).
- **1948, Shannon**: credits Nyquist and Hartley (PDF p. 1), asks for a measure of "choice or uncertainty", states three requirements and derives -K Σ p_i log p_i (Theorem 2, PDF pp. 10-11). He calls the theorem "in no way necessary for the present theory" and rests the definition on its consequences (PDF p. 11). Joint and conditional entropy are in the same section (PDF p. 12).
- **1951, Shannon**: estimates the entropy of printed English from human guesses ([Prediction and Entropy of Printed English](https://www.princeton.edu/~wbialek/rome/refs/shannon_51.pdf)).
- **1955, Miller**: a correction for the bias of the sample entropy (via [Paninski 2003](https://www.stat.columbia.edu/~liam/research/pubs/info_est-nc.pdf), PDF pp. 7, 12-13; Miller not opened).

The often told story that von Neumann suggested the name "entropy" appears as hearsay in Bishop ("It is said that", PDF p. 75). Omit it, or keep the hedge.

## 3. Self-information

The **self-information** (Shannon information content, surprisal) of outcome x is h(x) = -log p(x) for p(x) > 0 ([MacKay](https://www.inference.org.uk/itprnn/book.pdf), eq. 2.34, PDF p. 44; Bishop eq. 1.92, PDF p. 69).

**Why a logarithm.** Ask for a function I(u) of the probability u in (0, 1] with (a) I(uv) = I(u) + I(v), since independent observations should add, and (b) I non-increasing, since rarer is more surprising. Then I(u) = -c ln u with c >= 0; c > 0 is the choice of unit. (Bishop states this and leaves it as Exercise 1.28, PDF p. 68; MacKay motivates additivity, PDF p. 80.)

Proof [A] (ours, standard): set g(t) = I(e^{-t}) for t >= 0. Then g(s + t) = g(s) + g(t) and g is non-decreasing. Additivity gives g(r) = r g(1) for rational r >= 0, and monotonicity squeezes every real t between rationals.

Separate three things: h(x) is a number attached to one outcome; H is its mean; neither says anything about usefulness or meaning. Shannon's scope is uncertainty of selection.

**Units.** log_2 gives bits, ln gives nats. H_2 = H / ln 2; 1 nat = 1.4427 bits, 1 bit = 0.6931 nat (Polyanskiy and Wu, PDF p. 33; Bishop, PDF p. 70). This project's `log` is natural (`src/notation.md`); print the unit with every number. Probability 0.001 is 10.0 bits, probability 0.5 is 1 bit (MacKay figure 4.1, PDF p. 79).

## 4. Entropy of a random variable

**Definition.** X takes values in a countable set 𝒳 with p(x) = P(X = x).

H(X) = E[-log p(X)] = -Σ_x p(x) log p(x), with 0 log 0 = 0.   (1)

(Polyanskiy and Wu, Definition 1.1, PDF p. 33; MacKay eq. 2.35, PDF p. 44.) The convention is the limit u log u -> 0 as u -> 0+ (Bishop, PDF p. 69). Every term is nonnegative, so the sum is well defined in [0, ∞]. Note that p appears twice: it is both the function being averaged and the law that averages. Replacing one of them gives cross-entropy (`<Link id="cross-entropy" />`).

H is a property of the law: relabelling outcomes by a bijection leaves it unchanged (Polyanskiy and Wu, Theorem 1.4(c), PDF p. 36). A real-valued X and 1000 X have the same entropy and very different variances.

**Binary entropy.** h_b(θ) = -θ log θ - (1 - θ) log(1 - θ): zero at θ = 0, 1, maximal at 1/2, concave, with derivative log((1 - θ)/θ), infinite at both ends (Polyanskiy and Wu, Example 1.1, PDF p. 34). Figure 2. h_b(0.1) = 0.47 bit, h_b(0.01) = 0.081 bit (MacKay, PDF p. 79).

**It can be infinite** [A]. P(X = k) ∝ 1/(k ln² k), k >= 2, is a distribution with H = ∞ (Polyanskiy and Wu, Example 1.3, PDF p. 35). So subtractions of entropies need a finiteness condition.

**Operational reading, one paragraph only.** The least expected number of yes/no questions that identifies X lies between H_2(X) and H_2(X) + 1. For probabilities (1/2, 1/4, 1/8, 1/8) it is exactly H_2 = 1.75 (Polyanskiy and Wu, PDF p. 38). The proof belongs to `cross-entropy`.

## 5. Extremes and concavity

**Theorem.** (i) H(X) >= 0, with equality iff X is almost surely constant. (ii) If |𝒳| = K, H(X) <= log K, with equality iff p(x) = 1/K for all x.

**Proof.** (i) -p log p >= 0 on [0, 1] and vanishes only at 0 and 1; a sum of such terms is zero only if every p(x) is 0 or 1, and they total 1. (ii) Let S = {x: p(x) > 0}. Using ln u <= u - 1, equality only at u = 1:

H(X) - ln K = Σ_S p(x) ln(1 / (K p(x))) <= Σ_S p(x) (1/(K p(x)) - 1) = |S|/K - 1 <= 0.

Equality needs K p(x) = 1 on S and |S| = K. ∎ (Ours presentation. Published: Polyanskiy and Wu, Theorem 1.4(a, b), PDF pp. 36-37, by Jensen; MacKay eq. 2.36, PDF p. 45; Shannon, PDF p. 11.)

The difference ln K - H(p) equals KL(p ‖ uniform): one line, link `kl`. Say which assumption gives uniformity: only a fixed finite set of K outcomes. With other constraints (a fixed mean energy) the maximiser changes (`softmax`). On countably infinitely many outcomes there is no uniform law and no upper bound.

**Perplexity** exp H lies in [1, K]: the size of a uniform law with the same entropy (Murphy, eq. 6.19, PDF p. 241). Mention and link `cross-entropy`.

**Concavity.** H(λ p1 + (1 - λ) p0) >= λ H(p1) + (1 - λ) H(p0). Proof (ours, after section 6): draw B ~ Bernoulli(λ), then X ~ p_B. X has the mixture law, H(X) >= H(X | B) = λ H(p1) + (1 - λ) H(p0). With the chain rule, also H(X) <= H(X | B) + H(B): mixing adds at most the uncertainty about which component was drawn. Shannon states that averaging the probabilities by a doubly stochastic matrix increases H (PDF p. 12, property 4).

## 6. Joint entropy, conditional entropy, chain rule

**Joint** entropy is (1) applied to the pair: H(X, Y) = E[-log p(X, Y)] (Polyanskiy and Wu, Definition 1.2, PDF p. 34).

**Conditional** entropy averages the entropy of each conditional law:

H(Y | X) = Σ_x p(x) H(Y | X = x) = E[-log p(Y | X)].   (2)

(Polyanskiy and Wu, Definition 1.3, PDF p. 35; MacKay eqs. 8.3-8.4, PDF p. 150; Shannon writes H_x(y), PDF p. 12.) Separate: H(Y | X = x) is a number for one observed x; H(Y | X) is its average, a number, not a random variable. Values with p(x) = 0 do not enter.

**Theorem (chain rule).** H(X, Y) = H(X) + H(Y | X), and for n variables

H(X_1, ..., X_n) = Σ_i H(X_i | X_1, ..., X_{i-1}).   (3)

**Proof.** On the support, p(x, y) = p(x) p(y | x). Take -log and then expectation. All three terms are nonnegative, so the identity holds in [0, ∞] with no finiteness assumption. Induct for (3). ∎ (Polyanskiy and Wu, Theorem 1.4(e, g), PDF p. 37; Murphy eqs. 6.15-6.18, PDF pp. 240-241.) Only H(Y | X) = H(X, Y) - H(X) needs H(X) < ∞.

The identity uses no independence. The order of the variables changes the terms and not the sum.

**Functions.** H(Y | X) = 0 iff Y is a function of X almost surely (from (2) and theorem (i)). Hence H(f(X)) <= H(X), with equality, when H(X) < ∞, iff f is one-to-one on the support (Polyanskiy and Wu, Theorem 1.4(f), PDF p. 37): H(X) = H(X, f(X)) = H(f(X)) + H(X | f(X)). Processing cannot create entropy. Randomised processing can.

**Grouping** is the chain rule with X = f(Y). Shannon's figure 6 (Figure 1 here): H(1/2, 1/3, 1/6) = H(1/2, 1/2) + 1/2 H(2/3, 1/3) = 1.459 bits (ours arithmetic). MacKay gives the general recursion (eqs. 2.43-2.44, PDF p. 46).

## 7. Conditioning reduces entropy, on average

**Theorem.** If H(Y) < ∞ then H(Y | X) <= H(Y), with equality iff X and Y are independent.

**Proof** (ours presentation). Over pairs with p(x, y) > 0,

H(Y | X) - H(Y) = Σ p(x, y) ln [p(x) p(y) / p(x, y)] <= Σ [p(x) p(y) - p(x, y)] <= 0.

Equality requires p(x, y) = p(x) p(y) on the support and no product mass outside it. ∎ (Published: Polyanskiy and Wu, Theorem 1.4(d), PDF pp. 36-37; Murphy eq. 6.16, PDF p. 241; Shannon, PDF p. 12.) The gap H(Y) - H(Y | X) is the **mutual information** I(X; Y) >= 0 (MacKay eq. 8.8, PDF p. 151). Define it in one sentence, link `infonce`.

Consequence: H(X_1..X_n) <= Σ H(X_i), equality iff mutually independent (Polyanskiy and Wu, PDF p. 37).

**The likely mistake.** "An observation can only reduce uncertainty" is false for one value. Take U, V independent fair bits, X = U OR V. H(X) = h_b(1/4) = 0.811 bit, H(X | V = 0) = 1 bit, H(X | V = 1) = 0, average 0.5 bit (Polyanskiy and Wu, PDF p. 71; arithmetic ours).

## 8. Worked example: the teacher's target in a two-pair batch

The toy is section 8 of the `expectation` pack, so that the two chapters share numbers. **It is ours, not TinyCLIP's data.** TinyCLIP's student matches the teacher's batch softmax with a cross-entropy ([Wu et al. 2023](https://arxiv.org/pdf/2309.12314), eqs. 1-3, PDF p. 3).

Two concepts a (probability 3/4) and b (1/4); a batch holds two i.i.d. image-caption pairs. Look at image 1. S says whether the two pairs share a concept. The teacher's row gives its own caption and the other caption probabilities (1/2, 1/2) if same (logits equal), and (0.9, 0.1) if different (teacher logits ln 9 and 0). Let J ∈ {own, other} be a label drawn from that row. J is a device for reading the row as a law; training does not draw it.

| S | P(S) | P(J = own given S) | H(J given S), nats | bits |
| --- | --- | --- | --- | --- |
| same | 5/8 | 0.5 | 0.6931 | 1.000 |
| different | 3/8 | 0.9 | 0.3251 | 0.469 |

- H(J | S) = (5/8)(0.6931) + (3/8)(0.3251) = **0.5551 nats** (0.801 bit).
- P(J = own) = (5/8)(1/2) + (3/8)(0.9) = 0.65, so H(J) = 0.6474 nats. H(J) - H(J | S) = 0.0923 nats = I(S; J).
- For S = same, H(J | S = same) = 0.6931 **exceeds** H(J) = 0.6474, though the average falls.
- H(S) = 0.6616, so H(S, J) = H(S) + H(J | S) = 1.2167 nats. The other order: H(J) + H(S | J) = 0.6474 + 0.5692.

What it shows. The CLIP one-hot target has entropy 0 in every batch. The teacher's row has positive entropy: it spreads mass over the other caption. When the two pairs share a concept the row is uniform, the maximum ln 2, and says the teacher cannot tell the captions apart.

Bridge sentence only: the expected student loss in that toy is 0.5823 nats; its floor is H(J | S) = 0.5551, and the excess 0.0272 is a KL term (`<Link id="cross-entropy" />`, `<Link id="affinity" />`). A raw distillation loss value therefore mixes the teacher's entropy, which the student cannot change, with the mismatch, which it can.

Scale: a row over a batch of B captions has H <= ln B. At B = 32,768 this is 10.40 nats = 15 bits. The batch size comes from the `affinity` pack and was not reopened here; cite it there or keep B symbolic.

Limits of the example: softmax rows are model outputs, not observed frequencies, and their entropy depends on the temperature (`temperature`). Do not call it the uncertainty of the data.

## 9. Entropy per symbol of a sequence

For a stationary source the chain rule gives the block entropy as a sum of conditional entropies F_N = H(N-th letter | N - 1 preceding). Conditioning on more of the past cannot raise it, so F_N is non-increasing and has a limit H, the entropy per letter (Shannon 1951, eqs. 1-2, PDF p. 2; monotonicity is ours via section 7 and stationarity). A block of N letters then costs about N H, far below N times the single-letter entropy when letters depend on each other. `gpt` states the same chain rule over tokens.

**Experiment (Shannon 1951).** A person guesses a text letter by letter; the number of guesses needed is recorded (Table I, PDF p. 6). With the ideal predictor's frequencies q_i of being right on guess i,

Σ_i i (q_i - q_{i+1}) log i <= F_N <= -Σ_i q_i log q_i (eq. 17, PDF p. 10).

- From frequency tables, 26 letters: log_2 26 = 4.70, F_1 = 4.14, F_2 = 3.56, F_3 = 3.3 bits (PDF pp. 2-3).
- Human bounds, 27 symbols (PDF p. 12): with 0 preceding letters 3.19 to 4.03 bits; with 99 preceding letters **0.6 to 1.3 bits**. Figure 4.
- Conclusion in the paper: about 1 bit per letter over 100 letters of context, redundancy about 75% (PDF p. 1).

Caveats to print: samples were 100 passages from one book (Dumas Malone, "Jefferson the Virginian", PDF p. 6); the lower bound is proved for the ideal predictor, not a person; Shannon reports "considerable sampling error" (PDF p. 12), and the tabulated bounds are not monotone although the ideal ones are. These are bounds for a predictor, not a measurement of English as such.

## 10. Estimating entropy from samples

The **plug-in** estimate puts the observed frequencies p̂ into (1). H is concave and E p̂ = p, so by Jensen E H(p̂) <= H(p): it is biased **downward**, strictly unless p is a point mass (Paninski eq. 3.5, PDF p. 10). No unbiased estimator of H exists (Paninski, Proposition 8, PDF p. 46; the reason given there is that E of any estimator from N samples is a polynomial in the p_i, and H is not).

Ours, exact: a fair bit has H = 1 bit; the expected plug-in value is 0, 0.5, 0.781, 0.923 bits for N = 1, 2, 4, 10.

**Miller-Madow correction**: add (m̂ - 1)/(2N) nats, m̂ the number of outcomes observed (Paninski, PDF p. 7). It is the first-order term for N large against the number of outcomes m, and fails when N is comparable with m. Paninski's figure 1 (Figure 5 here): uniform on m = 500 (H = 8.97 bits, ours); at N = 1000 the estimates cluster near 8.6, visibly below the truth, with small spread. His conclusion: the variance is small and the bias large until N ≫ m (PDF p. 10), and bias-corrected estimators can still be contaminated (abstract, PDF p. 1). So a tight error bar around a plug-in entropy says little about its accuracy.

Do not propose a preferred estimator: none was compared here beyond these two.

## 11. Variants

| quantity | formula | keeps the chain rule | use |
| --- | --- | --- | --- |
| Shannon H | E[-log p(X)] | yes | default |
| Hartley H_0 | log of support size | no, in general | only the number of possible outcomes matters |
| Rényi H_α | log(Σ p^α)/(1 - α) | no, in general (additive for independent pairs) | emphasis on frequent (α > 1) or rare (α < 1) outcomes |
| min-entropy H_∞ | -log max p | no | guessing in one try, cryptography |

Sources: Polyanskiy and Wu eq. 1.4 and properties (PDF pp. 38-39): 0 <= H_α <= log m, non-increasing in α, tends to H as α -> 1, and fails only subadditivity among their six axioms. Csiszar (PDF pp. 4-5) for additivity and operational uses. The "chain rule" column is ours inference from Shannon's uniqueness theorem; check before printing or drop the column.

Mention **variance** as the rival a student would propose for "spread": it changes under relabelling and is undefined for token identities (section 4).

## 12. Limits, check yourself

- Blind to meaning and geometry: two laws with the same probability list have the same H.
- A property of a law. An "entropy of this string" presupposes a model of its source.
- Continuous X: the density analogue can be negative and depends on units. `cross-entropy` owns it; one sentence and a link.
- Unbounded on countable alphabets (section 4).
- Hard to estimate when outcomes are many (section 10).
- Likely mistakes: mixing bits and nats; H(Y | X = x) for H(Y | X); "conditioning always reduces"; "high entropy means informative for my task"; reading softmax entropy as calibrated uncertainty.

Seeds (ours):
1. Three outcomes (1/2, 1/4, 1/4): H in bits and nats. (1.5 bits, 1.0397 nats.)
2. In section 8 let P(a) = 1/2. H(J | S)? (P(same) = 1/2: (0.6931 + 0.3251)/2 = 0.5091 nats.)
3. New setting: a tokeniser splits a word into pieces deterministically and reversibly. What happens to the entropy of the word? (Unchanged: one-to-one maps preserve H. The sum of per-piece conditional entropies equals it, by (3), if the sequence has an end marker.)
4. Show H(Y | X, Z) <= H(Y | X). (Apply section 7 inside each value of X and average.)
5. A vocabulary of 50,000 and 10,000 samples: why distrust the plug-in entropy? (Downward bias; N < m, so at most ln 10,000 = 9.21 nats can ever be reported, ln 50,000 = 10.82.)

## 13. Appendix material

**A. Shannon's uniqueness theorem.** Requirements: H continuous in the p_i; for equiprobable outcomes increasing in n; a choice split into successive choices adds as the weighted sum (PDF p. 10). Then H = -K Σ p_i log p_i, K > 0 (PDF p. 11). Proof (PDF pp. 28-29): with A(n) = H of n equal options, splitting gives A(s^m) = m A(s); monotonicity then forces A(n) = K log n (compare s^m <= t^n < s^{m+1}); for rational p_i = n_i/Σn_j split a uniform choice into a choice of group then a member: K log Σn = H(p) + K Σ p_i log n_i; continuity extends to all p. Faddeev and later authors weaken the requirements; other axiom sets exist (Csiszar, PDF pp. 3-4; Polyanskiy and Wu, section 1.2, PDF p. 38).

**B. Counting sequences.** For n_i = n p_i, with k letters:
(n + 1)^{-(k-1)} e^{n H(p)} <= n!/(n_1! ... n_k!) <= e^{n H(p)}
(Polyanskiy and Wu, Proposition 1.5, PDF pp. 40-41). So H(p) is the exponential growth rate of the number of strings with letter frequencies p. Proof of the upper bound: each such string has probability e^{-n H(p)} under i.i.d. p, and the probabilities total at most 1.

**C.** Proof that additivity forces the logarithm (section 3).

## Figures

In `public/figures/entropy/`. All under 70 KB; checked on a contact sheet scaled to 390 px wide, not in the app.

1. `shannon-grouping.webp` (section 6). "One choice among three, made at once or in two steps. The second step happens half the time, so its entropy is weighted by 1/2. Shannon 1948, figure 6."
2. `shannon-binary-entropy.webp` (section 4). "Binary entropy in bits against p: zero at certainty, one bit at p = 1/2. Shannon 1948, figure 7." The `cross-entropy` pack has the same figure; keep it here and let that chapter link, if the coordinator agrees.
3. `mackay-surprisal-entropy.webp` (section 3). "Left: self-information log_2(1/p) of one outcome. Right: its average for a two-outcome law. MacKay 2003, figure 4.1." Small labels; check at 390 px.
4. `shannon51-english-bounds.webp` (section 9). "Upper and lower bounds, in bits per letter, on the conditional entropy of English from human guessing, against context length. Shannon 1951, figure 4." **Poor scan**: axis labels are rough. Print the numbers of section 9 beside it, or drop it.
5. `paninski-plugin-bias.webp` (section 10). "Sampling distribution of the plug-in entropy for a uniform law on 500 outcomes. The dot is the true value; the spread shrinks long before the bias does. Paninski 2003, figure 1." Their N is our n, their m our K.
6. `murphy-information-diagram.webp` (section 7). "Marginal, joint and conditional entropy, and mutual information, as regions of two overlapping discs. Murphy, Probabilistic Machine Learning, figure 6.4, drawing by Katie Everett." The diagram is a mnemonic; with three variables a region can be negative (Polyanskiy and Wu, PDF p. 71).

**Licences (flag for the owner).**
- MacKay: "Copyright Cambridge University Press 2003. On-screen viewing permitted. Printing not permitted." No reuse grant. Drop figure 3 or redraw if the site's policy needs one.
- Murphy: book is CC BY-NC-ND (cropping may count as adaptation), and this figure is "used with kind permission of Katie Everett", so the book licence may not cover it.
- Shannon 1948 and 1951 (Bell System Technical Journal) and Paninski (MIT Press): no open licence seen.
- Polyanskiy and Wu: free version is for personal use, "not for redistribution"; cite only, no figures.
- Csiszar 2008 is marked open access (MDPI); no figure used.

## 14. Sources opened

| id (`.sources/`) | link | pages used (PDF) | for |
| --- | --- | --- | --- |
| `shannon48` | https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf (link not checked against the local copy) | 1, 10-12, 28-29 | original |
| `shannon51` | https://www.princeton.edu/~wbialek/rome/refs/shannon_51.pdf | 1-3, 6, 10-12 | experiment |
| `hartley28` | https://monoskop.org/images/a/a6/Hartley_Ralph_VL_1928_Transmission_of_Information.pdf (all pages OCR) | 1, 6 | precursor |
| `polyanskiy-wu` | https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf | 33-41, 71 | theory textbook |
| `mackay03` | https://www.inference.org.uk/itprnn/book.pdf | 44-46, 79-80, 150-152 | textbook |
| `bishop-web` | https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf (link not fetched) | 68-70, 75 | textbook |
| `pml-book` | https://probml.github.io/pml-book/book1.html (link not fetched) | 240-241, 249 | textbook |
| `csiszar08` | https://doi.org/10.3390/e10030261 | 1-5 | axiomatics |
| `paninski03` | https://www.stat.columbia.edu/~liam/research/pubs/info_est-nc.pdf | 1, 7, 10-11, 46 | later test of the estimator |
| TinyCLIP | https://arxiv.org/pdf/2309.12314 | 3, as recorded in the `expectation` pack; not reopened | example |

## 15. Gaps

- Miller 1955, Faddeev 1956, Rényi 1961, Boltzmann, Gibbs, Nyquist and Cover and Thomas were not opened. Cite them only through the sources named. Cover and Thomas, the standard textbook here, is not in the book collection.
- Paninski's derivation of the Miller-Madow term (PDF pp. 12-13) was not read; page 7 gives the formula.
- Fano's inequality (small H(Y | X) and prediction error) is left out; if wanted, Polyanskiy and Wu section 3.6, PDF p. 80 onward, not read.
- The "chain rule" column of section 11 is unsourced.
- Shannon's monotonicity of F_N assumes stationarity; say so wherever it is used.
