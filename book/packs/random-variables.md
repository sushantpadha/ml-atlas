# Source pack: `random-variables` (random variables)

"Ours" marks an example or derivation made for this pack. None is new mathematics: present it as standard. Page numbers are **PDF pages** of the files in section 12. [A] marks appendix material. log is natural.

## 0. Assignment and frame

- `src/graph.ts` row: part 0, tier **full**, on route, parent `part0`, needs nothing. Title "Random variables". Question "How do we represent an uncertain outcome numerically?" Idea "A random variable maps each possible outcome to a number and has a probability distribution."
- `book/chapter-plans/random-variables.md` scope: "Map outcomes to values and distributions. Sampling produces realisations." There is no anchor entry, old chapter or frame, so this section is the frame.
- **Length.** `full` allows about 6,000 words, but the subject is narrow. Aim for a tight 3,000 to 4,000 words of body, with section 8 as appendices. Do not pad.
- **Reader.** A capable undergraduate (`docs/style/writing.md`). No analogies.

**Question.** The student computes probabilities of events but has no single object for "the loss on a random example" or "the output of a unit on a random input": which part is random, which is a fixed function, and what table or function describes the result.

**Main result.** A measurable map X from a probability space carries the probability P to a probability P_X on its values, P_X(B) = P(X⁻¹(B)). For real X this law is fixed by one function, F_X(x) = P(X ≤ x). Masses and densities are two special ways of writing it, and some laws have neither.

**Essence** (two sentences, grounded in Kolmogorov PDF pp. 15–16):

> **Random variables.** A random variable is a fixed function X on a set of outcomes, and only the outcome ω it is applied to is random; X(ω) is the realised value. Its distribution is the probability X carries onto its values, P_X(B) = P({ω : X(ω) ∈ B}), so every question about X alone is answered by P_X.

**Boundaries.** `expectation` owns means and all averaging. `sampling` owns drawing values, the inverse CDF method and the probability integral transform (give at most one forward sentence). `bayes` owns conditioning. `gaussians` owns the normal family. `entropy` and `cross-entropy` use the law of a label or token. Do not define or derive any of these here.

**Graph obligations.** `expectation`, `bayes`, `entropy`, `sampling` and `discriminative-generative` list this chapter in `needs` (`expectation` also has it as parent). So define: event, random variable, realised value, law, pmf, density, CDF, function of a random variable, equality in law, joint law and marginal (the last for `bayes` and `discriminative-generative`). No `sameIdeaAs` or `leadsTo` entry naming this id was found by grep. Link forward with `<Link>` to those five chapters; they are planned stubs.

## 1. Sections

| # | Title | Words |
| --- | --- | --- |
| 1 | Introduction and history | 700 |
| 2 | Outcomes, events and random variables | 600 |
| 3 | The distribution as a pushforward measure | 600 |
| 4 | Probability mass, density and cumulative distribution functions | 800 |
| 5 | Functions of a random variable | 500 |
| 6 | A rectified unit with a uniform input | 400 |
| 7 | Equality in distribution and joint distributions | 300 |
| 8 | Limits of the description, then Check yourself | 350 |
| A | Appendix: measurability | 250 |

**Introduction, in order.** (a) The student can assign probabilities to events. (b) A computation on an uncertain input, such as a loss or a unit's output, needs a name for the number before the input is known. (c) The naive phrase "a variable with a random value" does not say what is fixed; the function view does. (d) Core statement. (e) The limit: the law of X forgets which outcome produced a value, so it cannot say how X relates to another variable.

## 2. History with credit

- **Measure and probability.** Borel is usually considered the founder of measure theory (1894 to 1898), and Lebesgue built integration on it from 1901 ([Shafer and Vovk 2006](https://arxiv.org/abs/1802.06071), PDF p. 20). Radon (1913) and Fréchet (1915) made measure and integration abstract, so that they apply on any set with a countably additive set function (PDF p. 21).
- **Before 1933.** Steinhaus (1923) modelled infinite sequences of coin tosses by Lebesgue measure on [0, 1], and used the Rademacher functions, which are independent random variables as functions on the interval (PDF p. 30). Khinchin's section of Khinchin and Kolmogorov (1925) represented random variables as functions on [0, 1] (PDF p. 30).
- **Kolmogorov 1933**, *Grundbegriffe der Wahrscheinlichkeitsrechnung*. It states that random variables are, mathematically, functions measurable with respect to the probability, expectations are Lebesgue integrals, and that Fréchet's work had first explained this analogy fully ([translation](https://www.york.ac.uk/depts/maths/histstat/kolmogorov_foundations.pdf), PDF p. 9; see also Shafer and Vovk PDF pp. 21–22). Chapter III defines the law of a function and the random variable (translation PDF pp. 15–16).
- **Credit.** Shafer and Vovk (PDF p. 45) argue that Kolmogorov's contribution in the framework was more rhetorical and philosophical than mathematical: the consistency theorem was mostly Daniell's and the conditional probability machinery Nikodym's. This is their assessment; attribute it. Do not write that Kolmogorov invented the idea of a random variable.
- **Terminology** ([Miller, Earliest Known Uses, R](https://mathshistory.st-andrews.ac.uk/Miller/mathword/r/), reporting OED and David 1998): "random variables" appears in *Biometrika* in 1914; Cantelli wrote *variabile casuale* in 1916; Kolmogorov used *zufällige Größe* in 1933; Cramér's book *Random Variables and Probability Distributions* (1937) made the English term visible. "Chance variable" and "stochastic variable" did not survive. These are attestations, so do not write "first".
- **An anecdote, optional.** Doob recalled that Feller and Doob tossed a coin to choose between "random variable" and "chance variable" for their books, and Feller won (Miller, same page, quoting *Statistical Science* 1997, p. 307).
- **Convention.** Kolmogorov defined F(a) = P{x < a}, continuous from the left (translation PDF pp. 14, 16). Modern texts, and this atlas, use ≤, continuous from the right.

## 3. Definitions and assumptions

Symbols (not in `book/notation.md`; introduce them here): Ω set of outcomes, ω an outcome, A an event, P a probability, X, Y random variables, x, y values, P_X law, F_X CDF, p_X pmf or density.

1. **Probability space.** A set Ω of outcomes, a collection 𝓕 of subsets called events (closed under complement and countable union), and P on 𝓕 with P(A) ≥ 0, P(Ω) = 1 and countable additivity over disjoint events. Kolmogorov's six axioms use a field plus a continuity axiom VI, which gives countable additivity (Shafer and Vovk PDF p. 45; translation PDF p. 12 for axiom VI).
2. **Standing assumption.** For a finite or countable Ω take 𝓕 to be all subsets; then every function on Ω is a random variable. Say this early so the measurability condition does not obstruct the reader.
3. **Random variable** (real). A function X : Ω → ℝ such that {ω : X(ω) ≤ x} is an event for every x. Kolmogorov's form uses < (translation PDF p. 16); the two are equivalent for a σ-field (ours, standard). Ross: "real-valued functions defined on the sample space" (PDF p. 132). More generally X can take values in another set (a label, a token, a vector), with preimages of the chosen sets required to be events (Kolmogorov PDF p. 15 starts from maps into any set).
4. **Realised value.** x = X(ω) for the ω that occurred. X is the function, x is a number. {X ≤ x} abbreviates an event in Ω.
5. **Why a function, with an example** (Ross PDF p. 132). Toss three fair coins, so |Ω| = 8. Y = number of heads takes 0, 1, 2, 3 with probabilities 1/8, 3/8, 3/8, 1/8. Three outcomes give Y = 1, so a value does not identify an outcome.

**Trap to name in the chapter.** Grinstead and Snell Definition 1.1 (PDF p. 26) says X "represents the outcome" and calls its values the sample space. Murphy (PDF p. 65) also calls the set of values the sample space. Both are valid when Ω is chosen as the value set and X is the identity, which is a special choice. Keep Ω (outcomes) and the value set distinct. The choice of Ω is not unique: for two tosses one may record ordered results, counts or unordered pairs (Grinstead PDF p. 27).

## 4. The law as a pushforward

**Definition.** P_X(B) = P(X ∈ B) = P(X⁻¹(B)). Also called the distribution, or the pushforward of P by X. Kolmogorov calls it the "probability function" of the map (translation PDF p. 15).

**Theorem 1.** P_X is a probability on the value set.
*Proof.* Preimages preserve set operations: X⁻¹(B₁ ∪ B₂ ∪ …) = X⁻¹(B₁) ∪ X⁻¹(B₂) ∪ …, and disjoint sets have disjoint preimages. Hence P_X(∪Bᵢ) = P(∪X⁻¹(Bᵢ)) = Σ P(X⁻¹(Bᵢ)) = Σ P_X(Bᵢ). Also P_X ≥ 0 and P_X(all values) = P(Ω) = 1. ∎ (Kolmogorov PDF pp. 15–16 gives this proof and leaves the preimage lemma to the reader.)

**Theorem 2 (composition).** If Y = g(X), then P_Y(B) = P_X(g⁻¹(B)).
*Proof.* Y(ω) ∈ B iff X(ω) ∈ g⁻¹(B). ∎ (Kolmogorov PDF p. 16, equation (2).) This is the important consequence: the law of a function of X needs P_X only, not Ω.

## 5. Mass, density and CDF

**Probability mass function.** If X takes countably many values, p_X(x) = P(X = x), with p_X ≥ 0, Σp_X = 1 and P(X ∈ B) = Σ_{x∈B} p_X(x) (Murphy PDF pp. 65–66; Ross PDF p. 138). Such X is **discrete**.

**Density.** f ≥ 0 is a density of X if P(X ∈ B) = ∫_B f(x) dx for the sets B of interest; then ∫f = 1 (Ross PDF p. 201; Grinstead Definition 2.1, PDF p. 67). Consequences:
- P(X = a) = 0 for every a (Ross PDF p. 202).
- f(x) is not a probability: f(x) dx approximates P(x ≤ X ≤ x+dx), and f can exceed 1. Grinstead's example: f(r) = 2r on (0, 1), the distance from the centre of a uniform dart on the unit disc, with f(3/4) = 3/2 and P(a ≤ R ≤ b) = b² − a² (PDF p. 68).
- A density is determined only up to sets of length zero (ours, standard: changing f at one point changes no integral). So "density at x" is not an intrinsic number without a regularity choice.
- A probability of zero does not make an event impossible (Grinstead PDF p. 63, the spinner).
- **Naming.** Ross calls X "continuous" when it has a density and notes it is also called absolutely continuous (PDF p. 201). Grinstead says not all continuous random variables have densities (PDF p. 67). Use "has a density", and avoid "continuous random variable" without saying which is meant.

**Cumulative distribution function.** F_X(x) = P(X ≤ x), defined for every real random variable (Ross PDF p. 138; Murphy PDF p. 67).

**Theorem 3.** F_X is nondecreasing, right continuous, tends to 0 at −∞ and 1 at +∞, P(a < X ≤ b) = F(b) − F(a), and P(X = a) = F(a) − F(a−).
*Proof* (ours, standard). For a < b, {X ≤ b} is the disjoint union of {X ≤ a} and {a < X ≤ b}, which gives monotonicity and the interval formula (Murphy PDF p. 66). The events {X ≤ x + 1/n} decrease to {X ≤ x}, so continuity of probability gives right continuity. The events {X ≤ −n} decrease to ∅ and {X ≤ n} increase to Ω, giving the limits. {a − 1/n < X ≤ a} decreases to {X = a}, giving the jump. ∎ Ross works the jump formula on a step function (PDF p. 185) and lists the properties in section 4.10 (PDF p. 183).

**Theorem 4 (determination).** F_X determines P_X on all Borel sets, and every F with these properties is the CDF of some law. Proof idea [A]: F fixes the probability of each half-open interval, and Carathéodory's extension theorem extends this uniquely. Source: Kolmogorov PDF p. 14 (left-continuous version). Do not prove it.

**Relations.** With a density, F(x) = ∫_{−∞}^x f and F′ = f where f is continuous (Grinstead Theorem 2.1, PDF p. 69; Ross PDF p. 204). Grinstead states F′ = f without the continuity condition; include the condition. For discrete X, F is a sum of jumps (a step function when the values are increasing and isolated, Ross PDF p. 139).

Table for the chapter:

| Description | Exists for | Gives a probability by | Value at x is |
| --- | --- | --- | --- |
| pmf | discrete X | summing | a probability |
| density | laws with a density | integrating | probability per unit length |
| CDF | every real X | differences | P(X ≤ x) |

## 6. Functions of a random variable

- **Discrete:** p_Y(y) = Σ_{x : g(x)=y} p_X(x) (Murphy PDF p. 96; example there: parity of a uniform on {1,…,10} gives 1/2, 1/2).
- **Always:** F_Y(y) = P(g(X) ≤ y), computed by solving the inequality for X (Murphy PDF p. 97; Grinstead PDF p. 219).
- **Theorem 5 (change of variables).** X has density f_X, g is strictly monotone with differentiable inverse h. Then f_Y(y) = f_X(h(y)) |h′(y)| on the range of g. *Proof:* for increasing g, {g(X) ≤ y} = {X ≤ h(y)}, so F_Y(y) = F_X(h(y)); differentiate. For decreasing g, F_Y = 1 − F_X(h(y)) (Grinstead Theorem 5.1 and Corollary 5.1, PDF pp. 218–219; Murphy PDF p. 97). The factor |h′| is what mass conservation requires: p_X dx = p_Y dy.
- **Not monotone:** for Y = X², F_Y(y) = F_X(√y) − F_X(−√y) for y > 0, so f_Y(y) = [f_X(√y) + f_X(−√y)]/(2√y) (Grinstead PDF p. 219).
- **Worked illustration.** U uniform on [0, 1], X = U²: F_X(x) = √x and f_X(x) = 1/(2√x) on (0, 1] (Grinstead Example 2.13, PDF p. 70). The density is unbounded near 0, yet it integrates to 1.
- [A] Vector case: f_Y(y) = f_X(h(y)) |det J_h(y)| for an invertible differentiable map (Murphy PDF p. 98). State only; link `chain` for Jacobians.

## 7. Main worked example: a rectified unit (ours, exact)

**Purpose.** A standard network unit turns an input with a density into an output with neither a pmf nor a density.

X is uniform on [−1, 1], so f_X = 1/2 there. Y = max(0, X) is the ReLU output. (ω can be taken to be x itself.) Realised values: ω = −0.4 gives y = 0; ω = 0.6 gives y = 0.6.

- {Y = 0} = {X ≤ 0}, so P(Y = 0) = 1/2.
- F_Y(y) = 0 for y < 0; (1 + y)/2 for 0 ≤ y ≤ 1; 1 for y > 1.
- Jump at 0: F_Y(0) − F_Y(0−) = 1/2.
- P(Y ≤ 1/2) = 3/4. P(0 < Y ≤ 1/2) = 1/4.
- **No density:** a density would give P(Y = 0) = 0, but it is 1/2.
- **No pmf:** the only value with positive probability is 0, with total mass 1/2 < 1.
- **Mixed law:** P_Y(B) = (1/2)·1[0 ∈ B] + ∫_{B∩(0,1]} (1/2) dy. It is half a point mass at 0 and half a uniform density on (0, 1].
- Z = 1[Y > 0] is discrete with P(Z = 1) = 1/2, another function of the same ω.
- **Theorem 5 does not apply** since ReLU is not strictly monotone: the whole interval [−1, 0] maps to one point.
- One-line variant: X standard normal gives the same atom 1/2 at 0, plus the normal density on y > 0.

Figure: `relu-pushforward.webp`.

## 8. Equality, joint laws and limits

**Three kinds of sameness.** X = Y as functions; X = Y with probability 1; X and Y equal in distribution (P_X = P_Y). Example (ours): U uniform on [0, 1] and V = 1 − U have the same law, but P(U = V) = P(U = 1/2) = 0.

**Joint law and marginal.** (X, Y) is one map into pairs, and its law is the joint distribution. p_X(x) = Σ_y p(x, y) (Murphy PDF p. 68). Marginals do not determine the joint. Murphy's table (PDF p. 68): p(0,0) = 0.2, p(0,1) = 0.3, p(1,0) = 0.3, p(1,1) = 0.2 has both marginals uniform; so does the table with all four entries 1/4 (the second table is ours). Define independence in one line (p(x,y) = p(x)p(y)) and leave its uses to `variance` and `bayes`.

**Limits.**
- The law of X alone says nothing about dependence on other quantities.
- A token id or class label can be encoded as an integer, but the order and differences of the codes carry no meaning, so a CDF or an average of the codes depends on an arbitrary labelling (ours; do not discuss expectation).
- A model's softmax output is the pmf it assigns to the next token. It is a modelling claim about the law, not the law of the data (ours; keep to one sentence).
- A distribution does not say how to draw from it (`sampling`), or what its average is (`expectation`).
- Some laws have neither mass nor density nor a mixture of the two (the Cantor distribution). **Not source-checked** here: omit or mark for the finisher to cite.

**[A] Measurability.** The condition in section 3 is exactly what makes P(X ≤ x) defined (Kolmogorov PDF p. 16). Ross notes density formulas hold for measurable sets, which include all sets of practical interest (PDF p. 201, footnote). Not every subset of [0, 1] can be given a length; the Vitali construction was **not source-checked**, so cite or omit. Sums, products and continuous functions of random variables are again random variables (standard; state only).

**Check yourself** (solutions for the finisher; do not print unless the house style does).
1. Y = max(0, X − 1/2) with X as in section 7: atom at 0 of mass 3/4, density 1/2 on (0, 1/2].
2. Clipping (new setting for Theorem 2): G = min(1, max(−1, 2X)). Atoms of mass 1/4 at ±1, density 1/4 on (−1, 1).
3. Give two variables with equal law that are never equal: X uniform on {−1, 1} and −X.

## 9. Figures

1. `figures/random-variables/relu-pushforward.webp` (ours, drawn with matplotlib, no licence issue). Three panels: the map, the CDF with its jump, the law. Caption: "A uniform input on [-1, 1] through max(0, x). The CDF jumps by 1/2 at zero. The bottom panel shows a probability mass (the stem) and a density (the dashed line) on one axis; they have different units." Alt: "ReLU map, its CDF with a jump of one half at zero, and the mixed distribution." In the text, map the figure's Y to section 7.
2. `figures/random-variables/grinstead-square-uniform.webp`: Grinstead and Snell Figure 2.13 (PDF p. 70), X = U². Caption: "Density and CDF of the square of a uniform number. The density is unbounded near zero while the CDF stays continuous. Source: Grinstead and Snell, Introduction to Probability, Figure 2.13." **Licence:** GNU Free Documentation License (book PDF p. 1); credit it and keep the licence notice. **Flag:** tick labels are small at 390 px; check in the browser and drop the figure if unreadable. Note the thick axis segments are the zero density outside (0, 1].

Murphy Figures 2.19 and 2.20 show transformed densities but the book is CC-BY-NC-ND, so they were not cropped. Four figures were not needed for this narrow chapter.

## 10. Survival and app obligations

No `book/chapters/random-variables.mdx` exists, so there are no section ids, widgets, examples or `book/exercises/random-variables.yaml` text to preserve (grep found none). Suggested ids: `history`, `definition`, `law`, `descriptions`, `functions`, `relu`, `joint`, `limits`, `check`, `appendix-measure`. Add `book/sources.json` ledger entries at drafting time for any source not already there. `docs/CHAPTER-TRACKER.md` lists the chapter as Pending; `docs/FEEDBACK.md` (2026-12-29) had deferred Part 0 basic maths, which the coordinator should reconcile. Not edited.

Suggested revision points: X is fixed, ω is random; P_X(B) = P(X⁻¹(B)); density is not probability; the CDF always exists; ReLU gives a mixed law; equal in law is not equal.

## 11. Open points

- Credit: Shafer and Vovk's view of Kolmogorov is interpretive. Fréchet's priority for the analogy is Kolmogorov's own statement.
- The Kolmogorov translation was read through OCR; re-check any quotation against the page image. Do not reproduce its pages as figures.
- Not opened: the German 1933 original, Cantelli 1916, the *Biometrika* 1914 use, Cramér 1937, Fréchet 1915. Miller's page is the source for them. Miller prints "A. Winter" for a 1934 use, probably Wintner; that use is omitted above.
- Cantor distribution and nonmeasurable sets: unsourced (section 8).
- The graph idea string says "to a number". Labels and vectors are covered by the general definition; no metadata change is needed.

## 12. Sources

| Source | File | Use |
| --- | --- | --- |
| Kolmogorov, Foundations of the Theory of Probability, 1933, trans. Morrison, [York copy](https://www.york.ac.uk/depts/maths/histstat/kolmogorov_foundations.pdf) | `library/papers/kolmogorov33/paper.pdf` | original definitions, OCR |
| Shafer and Vovk, The sources of Kolmogorov's Grundbegriffe, 2006, [arXiv:1802.06071](https://arxiv.org/abs/1802.06071) | `library/papers/shafer-vovk06/paper.pdf` | history |
| [Miller, Earliest Known Uses (R)](https://mathshistory.st-andrews.ac.uk/Miller/mathword/r/) | `library/papers/miller-mathword/r.html` | terminology |
| Grinstead and Snell, Introduction to Probability, 2003 | `/mnt/data/vault/books/Grinstead and Snell’s Introduction to Probability.pdf` | textbook, figure |
| Ross, A First Course in Probability (edition not checked) | `/mnt/data/vault/books/A-First-Course-in-Probability.pdf` | textbook |
| Murphy, Probabilistic Machine Learning: An Introduction, online 18 April 2025 | `pml-book` in `tools/sources.py` | ML textbook |

In `tools/sources.py` the names are `kolmogorov33`, `shafer-vovk06`, `grinstead`, `a-first-course`, `pml-book`.
