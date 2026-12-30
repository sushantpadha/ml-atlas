# Source pack: `sampling` (drawing from a law, independence, replacement, data construction)

"Ours" marks an example or derivation made for this pack. None is new mathematics: present it as standard. Page numbers are **PDF pages** of the files in section 11. [A] marks appendix material. Numbers are checked by `book/packs/sampling-check.py`.

## 0. Assignment

- `src/graph.ts`: part 0, tier **full**, on route, parent `expectation`, needs `random-variables` and `expectation`. Question "How can we approximate a distribution without listing every outcome?" Idea "Draw outcomes according to their probabilities and use the draws to estimate quantities."
- `book/chapter-plans/sampling.md`: "Distinguish draws from the underlying law. SGD uses sampled gradients." No anchor entry, frame or old chapter, so this pack is the frame. No section ids, figures or `book/exercises/sampling.yaml` text to keep.
- **Length.** The subject is narrow. Aim for 2,500 to 3,500 words of body.
- **Owns:** drawing from a given law (inverse CDF, discrete and continuous), ancestral two-stage draws, independent draws and what breaks independence, sampling with and without replacement, how mixing, repetition and filtering change the law of a draw.
- **Leaves:** sample averages, the law of large numbers, standard errors to `monte-carlo`; gradient estimators, their variance and reshuffling in optimisation to `sgd`; choosing tokens to `decoding` and `decoder-sampling`; negatives in the contrastive loss to `infonce`; the train-test gap to `generalisation`; likelihood to `mle`.
- **Uses:** law, CDF, pmf from `random-variables`; E f(Z) from `expectation`.
- New symbols (not in `book/notation.md`): D the law we want, S = (z_1..z_n) the stored records, n their number, I a drawn index, B the batch size (as in notation), U uniform on (0,1), Q the quantile function.

## 1. Frame

**Essence.** A draw is one realised value of a random variable with the stated law, and a batch of draws has a joint law that the sampling procedure fixes. Equal one-draw probabilities do not imply independence, and a dataset defines its own law, which need not be D.

**Core statement.**
> **Sampling.** To sample from P is to produce a value of a random variable whose law is P; B draws are independent samples only if their joint law is the product P × ... × P. The procedure that collects, mixes, filters and picks records determines both.

**Question.** The student can write E f(Z) over a law, but cannot say how a computer turns that law into data, or whether a loader's batch is B independent draws from it.

**Main results.**
1. (Realisation) For any CDF F and U uniform on (0,1), Q(U) with Q(u) = min{x : F(x) ≥ u} has CDF F.
2. (Replacement) For B uniform draws of indices from n records, the ordered laws with and without replacement differ in total variation by exactly 1 − Π_{j<B}(1 − j/n) ≤ B(B−1)/(2n), although each single draw is uniform under both.

**Abstract must state the limit:** the chapter fixes the law of the draws. It does not say how close an average over them is to the expectation (`monte-carlo`).

**Sections** (technical titles).

| # | Title | Establishes | Words |
| --- | --- | --- | --- |
| 1 | Introduction and history | a law is not yet data | 500 |
| 2 | Inverse transform sampling | a uniform number realises any real law | 600 |
| 3 | Independent and identically distributed draws | the product law and its assumptions | 600 |
| 4 | Sampling with and without replacement | same marginals, different joint law | 700 |
| 5 | The law of a constructed dataset | mixtures, repetition, filtering | 700 |
| 6 | Image-caption batches in TinyCLIP | the transfer | 400 |
| 7 | Limits, then Check yourself | | 300 |
| A | Appendix: the empirical law of a random dataset [A] | two levels of randomness | 300 |

## 2. Introduction and history

Order: (a) the student has a pmf, such as (1/2, 3/10, 1/5), and can compute expectations from it. (b) A program needs particular outcomes, and listing all outcomes is impossible for B records among hundreds of millions. (c) "Pick at random" does not say which joint law: the same four records give different batches under different rules. (d) Core statement. (e) Questions: how to realise a law; when draws are independent; what replacement changes; what a dataset's construction changes.

Dated facts, all from [Grinstead and Snell](https://math.dartmouth.edu/~prob/prob/prob.pdf), PDF pp. 17-19 (a textbook's account; the originals were not opened):
- **1927**, L. H. C. Tippett published 41,600 digits taken haphazardly from census reports (p. 18).
- **Late 1940s**, John von Neumann proposed generating numbers on the computer by squaring and keeping the middle digits (6235 → 38,875,225 → 8752) (p. 18).
- **1955**, the RAND Corporation printed 1,000,000 random numbers generated from electronic noise (p. 18).
- Von Neumann and Ulam's simulation of neutron transport at Los Alamos received the code name "Monte Carlo" (p. 19). Give this one sentence; the story belongs to `monte-carlo`.

A computer's usual generator is deterministic: the sequence is completely determined by the seed (p. 18), for example X_{n+1} = (a X_n + c) mod m. So "U uniform and independent" is a **model** of the generator. State it as the standing assumption of the chapter.

## 3. Inverse transform sampling

**Definition.** A **sample** (draw) from P is the realised value of a random variable X with P_X = P. The law is a fixed object; the draw is one number; repeated draws are several random variables.

**Discrete recipe** ([Ross](/mnt/data/vault/books/A-First-Course-in-Probability.pdf), PDF p. 462): for P(X = x_j) = p_j, draw U and return x_j when p_1 + ... + p_{j−1} < U ≤ p_1 + ... + p_j. The interval has length p_j, which is the proof.

**Worked example** (ours). pmf (0.5, 0.3, 0.2) on {1,2,3}; cumulative (0.5, 0.8, 1). u = 0.12 → 1; u = 0.50 → 1; u = 0.61 → 2; u = 0.93 → 3. Figure 1.

**Theorem 1** (general, standard). Let F be any CDF and Q(u) = min{x : F(x) ≥ u} for u in (0,1). Then X = Q(U) has CDF F.
*Proof.* The set {x : F(x) ≥ u} is nonempty (F → 1), bounded below (F → 0) and closed on the left (F is right continuous and increasing), so the minimum exists. If u ≤ F(x), then x is in the set, so Q(u) ≤ x. If Q(u) ≤ x, then F(x) ≥ F(Q(u)) ≥ u. Hence {Q(U) ≤ x} = {U ≤ F(x)}, whose probability is F(x). ∎

Textbooks state the continuous case: [Blitzstein and Hwang](http://probabilitybook.net), Theorem 5.3.1, PDF pp. 241-242, assume F continuous and strictly increasing on the support and use F⁻¹; they also prove the converse F(X) ~ Unif(0,1), which **needs continuity** (it fails for the pmf above, where F(X) takes only three values). Ross, Proposition 2.1, PDF p. 456.

**Example** (Ross PDF p. 456). F(x) = 1 − e^{−x} gives X = −log(1 − U), and −log U has the same law.

**What the theorem does not give.** It needs Q, which is cheap for a finite pmf and often unavailable in high dimensions. Do not promise a sampler for every law in practice. Rejection sampling (Ross p. 457) may be named in one sentence.

**Two-stage (ancestral) draws.** For p(s, z) = p(s) p(z | s), draw s from p(s), then z from p(z | s). The pair has law p(s, z), and keeping only z gives a draw from the marginal Σ_s p(s) p(z | s) ([Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf), PDF pp. 385-386, stated for any directed factorisation). This is how a mixed data source is drawn (section 6).

## 4. Independent and identically distributed draws

**Definition** (Grinstead and Snell, Definition 4.5, PDF p. 152). X_1..X_B are an independent trials process when they are mutually independent with a common law: P(X_1 = x_1, ..., X_B = x_B) = p(x_1) ··· p(x_B) (discrete case). Notation Z_1..Z_B ~ D i.i.d.

**Two separate conditions.** "Identically distributed" is about each marginal; "independent" is about the joint. A sequence with X_1 uniform on {a, b} and X_2 = X_1 has identical marginals and one bit of information.

**When the model is valid** (ours, a reading of the definitions). Each draw must use fresh randomness, leave the population unchanged, and use a rule that does not depend on earlier outcomes. Independent U_i then give independent Q(U_i).

**The learning assumption.** [Shalev-Shwartz and Ben-David](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf), PDF p. 38: the training set is assumed i.i.d. from D, "every x_i is freshly sampled according to D". Say that this is an assumption about how the data arose, which a shuffled file cannot establish. Records from one web page, frames from one video, or several captions of one image are plausibly dependent (ours, judgement).

**Three laws to keep apart.** D (the population we care about), the empirical law D_S (mass 1/n on each record; see `expectation`), and the law of a loader's batch. Uniform draws with replacement are i.i.d. from D_S **given S**. That says nothing about whether S came from D.

## 5. Sampling with and without replacement

**Definitions** ([Blitzstein and Hwang](http://probabilitybook.net), Theorems 1.4.7-1.4.8, PDF pp. 28-29). With replacement, each of B choices is among all n: n^B ordered outcomes. Without replacement a chosen item is excluded: n(n−1)···(n−B+1) outcomes, and none when B > n. Uniformity over these outcomes is an added assumption.

**Running example** (ours). Four image-caption pairs a1, a2, a3, b: three of concept a, one of concept b. Draw B = 2.

| Quantity | with replacement | without |
| --- | --- | --- |
| ordered outcomes | 16 | 12 |
| P(first pair is b), P(second is b) | 1/4, 1/4 | 1/4, 1/4 |
| number of b pairs = 0, 1, 2 | 9/16, 6/16, 1/16 | 1/2, 1/2, 0 |
| the same stored pair twice | 1/4 | 0 |
| two pairs of the same concept | 5/8 | 1/2 |

Figure 2, top. Say first what it is for: it shows equal marginals with different joint laws.

**Proposition** (standard). Without replacement, every position is uniform on the records, and the draws are exchangeable but, for B ≥ 2 and n ≥ 2, not independent.
*Proof.* The uniform law on ordered tuples of distinct indices is unchanged by permuting positions and by relabelling records; so each position is uniform. P(I_1 = i, I_2 = i) = 0, while the product of marginals is 1/n². ∎

**Theorem 2** (ours derivation of a standard fact). Let P be the law of B indices with replacement and E the event that they are distinct. The law without replacement is P(· | E), and the total variation distance is P(E^c) = 1 − Π_{j=0}^{B−1}(1 − j/n).
*Proof.* Under P every tuple has mass n^{−B}, so conditioning on E gives the uniform law on distinct tuples. The distance is the sum of the positive differences P(t | E) − P(t). These occur on E and add to 1 − P(E). P(E) is the product by the chain rule. ∎
**Corollary.** By a union bound over pairs of positions, P(E^c) ≤ B(B−1)/(2n).
In the example the distance is 1/4 on tuples. For the count of b pairs alone it is 1/8 (ours): a function of the draws can differ by less than the draws.

**Count form.** The number of marked items is Binomial with replacement and Hypergeometric without. With the marked fraction fixed and n → ∞ the Hypergeometric pmf converges to the Binomial (Blitzstein Theorem 3.9.3, PDF pp. 152-153).

**Large n is not automatically enough.** Theorem 2 depends on B²/n. Blitzstein p. 153: 1,200 draws from 1,000,000 with replacement repeat a ball with probability about 51%. Ours, for TinyCLIP's scale: B = 32,768 and n = 413,000,000 give P(some record repeats) = 0.727 under uniform draws with replacement. The expected number of repeating pairs is 1.30. So a repeat is likely while almost all records are distinct; the total variation statement and the practical effect are different questions.

**Passes over the data.** Permuting once and cutting into batches draws every record exactly once per pass. In the example with two batches of 2: P(b in batch 1) = 1/2 and P(b in both) = 0, so batch 2 is determined in its content of b by batch 1. Four draws with replacement miss b with probability (3/4)^4 = 81/256 ≈ 0.316. In general a with-replacement sample of size n contains on average a fraction 1 − (1 − 1/n)^n → 0.632 of distinct records ([Murphy](https://probml.github.io/pml-book/book1.html), PDF p. 187). Murphy PDF p. 323: minibatches are usually taken without replacement and reshuffled between epochs. Gradient consequences: link `sgd` and stop.

| Procedure | Records in one pass | Draws independent | Use when |
| --- | --- | --- | --- |
| with replacement | some repeat, some missed | yes, given S | the analysis needs i.i.d. draws, or weights are wanted |
| fresh permutation, without | each once | no | each record should be seen once |
| stream with a shuffle buffer | depends on the reader | no | data do not fit memory |

"Use when" is ours; do not present it as a sourced threshold.

## 6. The law of a constructed dataset

**Mixture** (law of total probability). If a source s is chosen with probability λ_s and then a record from p_s, one draw has law p(z) = Σ_s λ_s p_s(z). Uniform draws over the union of record sets of sizes n_s are the case λ_s = n_s / Σ n_s.

**Repetition.** Uniform over stored records, a pair stored k times among n records has probability k/n. Storing a1 twice gives it 2/5 in place of 1/4.

**Filtering** is conditioning: if only records with keep(z) = 1 remain, p(z | keep) = p(z) 1[keep(z)] / P(keep).

**Example** (ours). Source 1 = {a1, a2, a3}, source 2 = {b}.

| Construction | P(a_i) | P(concept b) |
| --- | --- | --- |
| uniform over all 4 | 1/4 | 1/4 |
| sources chosen 2:1 | 2/9 | 1/3 |
| filter removes a3 | 1/3 for a1, a2 | 1/3 |

Figure 2, bottom. What it shows: the law of concept b moves although no image or caption changed. Shuffling afterwards cannot undo it.

**Independent draws from the new law.** After any of these, uniform draws with replacement are still i.i.d., from the new law. Independence and "from D" are separate properties.

**A real construction.** [Schuhmann et al. 2021, LAION-400M](https://arxiv.org/abs/2111.02114), PDF p. 3: pairs come from image tags with alt-text in Common Crawl; those with alt-text under 5 characters or images under 5 KB are dropped; duplicates are removed with a Bloom filter on URL and alt-text; pairs with CLIP image-text cosine similarity below 0.3 are dropped (threshold chosen by human inspection); CLIP embeddings are also used to remove illegal content. PDF p. 4: 413M unique samples. So its empirical law is a law of pairs conditioned on passing these filters, one of them a model's own judgement. A Bloom filter on URL and alt-text does not remove the same picture at two URLs (ours, inference from the stated key).

## 7. Image-caption batches in TinyCLIP

**Stated by the paper** ([Wu et al. 2023](https://arxiv.org/abs/2309.12314); local `tiny`, `tiny-supp`):
- Trains on LAION-400M and YFCC-15M (main PDF p. 5).
- Batch size 32,768 on LAION-400M and 4,096 on YFCC-15M; image augmentation RandomResizedCrop (supplement PDF p. 1, Table 8). The crop is a further random draw, so two visits to one stored pair need not give one input (ours).
- "LAION+YFCC-400M": "the number of pairs is 400M, and each batch consists of 2:1 pairs sampled from the two datasets" (supplement PDF p. 1).

**Worked transfer** (ours; hedge as stated). Read 2:1 as LAION:YFCC, following the order of the names, and take 413M and 15M as sizes. A uniform draw over the union would be from YFCC with probability 15/428 = 0.035; the mixture gives 1/3. A given YFCC record is then about 13.8 times as likely per draw as a given LAION record ((1/3)/15M against (2/3)/413M). The paper does not say whether the draw is with replacement, which dataset gets 2, or how 32,768 splits (32,768/3 is not an integer). Its "400M" also does not equal 413 + 15.

**Why the joint law matters here.** Each batch supplies the other captions as negatives (`infonce`). Two pairs of the same concept in one batch make a caption that matches an image be treated as a negative. In the running example this happens in 5/8 of batches with replacement and 1/2 without. State only the probability; its effect on the loss belongs to `infonce`.

**Official code** ([microsoft/Cream, TinyCLIP `src/training/data.py`](https://github.com/microsoft/Cream/blob/main/TinyCLIP/src/training/data.py), and `params.py`; fetched 2026-12-29, commit a9e4359):
- `--dataset-resampled` (default off) is documented as "sampling with replacement for webdataset **shard** selection". A shard is a file of many records, so records of one shard arrive together: these are not independent record draws. `ResampledShards2` draws shard URLs with `random.choice(s)`, optionally weighted.
- Default webdataset path: the shard list is shuffled, split across nodes and workers, and records pass through a shuffle buffer (5,000, initial 1,000). A buffered shuffle is not a uniform permutation of the whole dataset (ours).
- CSV path: `DataLoader(shuffle=True)` or `DistributedSampler`. In PyTorch's sampler (installed source, `torch/utils/data/distributed.py`) a seeded permutation is split among replicas, and with the default `drop_last=False` some indices are repeated to make the split even.
- `data.py` reads `args.train_data_upsampling_factors`, but the fetched `params.py` does not define it, and the README gives no data flags. Do not say the released code is how the 2:1 mix was produced.

**Shard example** (ours). Shards {a1, a2} and {b1, b2}, one chosen uniformly and then read whole with B = 2: each position is concept a with probability 1/2, yet every batch holds a single concept. The product law would give a mixed batch half the time.

## 8. What to say in Limits, and Check yourself

Limits: a generator only models independence; i.i.d. from D cannot be checked from the order of a file; a dataset's law is defined by a construction that may not be fully published; agreement of one-draw frequencies does not test the joint law; how far a finite average lies from E f(Z) is `monte-carlo`.

Check yourself (answers for the writer):
1. pmf (0.2, 0.5, 0.3), u = 0.71: which value? (cumulative 0.2, 0.7, 1.0, so the third.)
2. n = 10, B = 3: distance between the two schemes? (1 − 0.9 · 0.8 = 0.28; bound 0.3.)
3. Using the main result in a new setting: a validation set of 1,000 is drawn with replacement from 50,000 records. Probability of no repeat? (Π(1 − j/50,000), ≈ 4.3 × 10^{−5}; ours.)
4. Source 1 has 900 records, source 2 has 100. Which λ makes each source-2 record twice as likely as each source-1 record? ((1−λ)/100 = 2λ/900 gives λ = 9/11, the source-1 weight.)
5. Every position of a batch is uniform. Does that make the batch i.i.d.? (No: permutation, or one-shard batches.)

## 9. Appendix material: the empirical law of a random dataset [A]

Two levels of randomness (ours, standard). Draw S = (Z_1..Z_n) i.i.d. from D, then indices I_1, I_2 uniform with replacement, independent of S. Given S, Z_{I_1} and Z_{I_2} are i.i.d. from D_S. Averaged over S, each has law D, but they are not independent: they are the same record with probability 1/n. For a label with P = p,

P(both positive) = p/n + (1 − 1/n) p² = p² + p(1−p)/n.

With p = 1/4, n = 4: 7/64 against 1/16 = 4/64. With n = 1 the two draws are identical. So "independent" must say what is being held fixed. This is the bootstrap's setting (Murphy PDF p. 187; [ISLP](https://www.statlearning.com/), PDF pp. 222-223), which we do not develop.

## 10. Figures

1. `figures/sampling/inverse-cdf.webp` (ours, 13 KB; drawn by `sampling-check.py`). Caption: "The CDF of the pmf (0.5, 0.3, 0.2). Entering at height u = 0.61 and reading the first value whose CDF reaches it gives X = 2; each value collects an interval of u as long as its probability." Alt: "Step CDF with jumps at 1, 2, 3; an arrow from height 0.61 meets the jump at 2."
2. `figures/sampling/batch-laws.webp` (ours, 52 KB). Caption: "Top: the number of concept-b pairs in a batch of two from a, a, a, b. Both rules give each position probability 1/4 of b, and the joint laws differ. Bottom: the probability of concept b in one draw under three constructions of the data." Alt: "Two bar charts: counts with and without replacement; probability of b equal to 1/4, 1/3 and 1/3."

Only two figures, against the brief's four to six: the chapter is narrow and source figures did not add to it. Not used: LAION-400M Figure 2 (acquisition workflow, PDF p. 3; the paper is CC BY 4.0, so it may be cropped with credit, but it shows infrastructure, has no law in it, and its small labels would not read at 390 px). Blitzstein and Murphy figures: no reuse licence (Murphy is CC BY-NC-ND). Checked at full size only, not in the app at 390 px.

## 11. Sources, and what could not be verified

| Source | Local | Used for |
| --- | --- | --- |
| Blitzstein and Hwang, *Introduction to Probability* | text `introduction-to-probability-by-joseph...`, book in `/mnt/data/vault/books/` | replacement, hypergeometric, universality |
| Ross, *A First Course in Probability* | text `a-first-course-in-probability` | simulation recipes (second textbook) |
| Grinstead and Snell (GNU FDL) | text `grinstead-and-snell...` | independent trials, generators, history |
| Shalev-Shwartz and Ben-David | text `understanding-machine-learning...` | i.i.d. assumption |
| Bishop 2006 | text `bishop` | ancestral sampling |
| Murphy, *Probabilistic Machine Learning* | text `pml-book` | bootstrap fraction, minibatches |
| Schuhmann et al. 2021 | `library/papers/laion400m/paper.pdf` | data construction |
| TinyCLIP paper and supplement | `library/papers/tiny/`, text `tiny`, `tiny-supp` | datasets, batch sizes, mixing |
| TinyCLIP code | `library/other/tinyclip-data/` | sampling procedures |

Gaps:
- No original paper on sampling theory was opened. Von Neumann's 1951 "Various techniques used in connection with random digits", the usual primary source for inverse and rejection sampling, did not download. Do not credit the inverse transform to anyone. Theorem 2's distance formula is a short derivation here; Freedman (1977) on the two schemes is the likely reference and was **not opened**.
- The Grinstead history is secondary.
- YFCC-15M's construction (how the 15M were selected from YFCC100M) was not opened. Do not describe it. The sizes "15M" and "413M" come from the dataset name and LAION's table; TinyCLIP may have downloaded fewer records.
- Blitzstein page numbers refer to the vault copy; its edition was not checked against the author's site. Ross and Bishop copies likewise.
- Whether TinyCLIP's published runs used `--dataset-resampled` is unknown.
- The code commit hash is the latest to touch `data.py` as reported by the GitHub API; the file was fetched from `main`.
