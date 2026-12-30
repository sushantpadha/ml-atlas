# Source pack: `monte-carlo` (sample-mean estimator and standard error)

"Ours" marks an example or derivation made for this pack. None is new mathematics, so present it as standard. All TinyCLIP numbers in the examples are **toy values** unless a paper page is given. Page numbers are PDF pages. Numbers are checked by `book/packs/monte-carlo-check.py`, which also draws the figures.

## 0. Assignment

- `src/graph.ts`: part 0, on route, needs `sampling`, `expectation`, `variance`. Question "How can sampled values estimate an intractable expectation?" Idea "Average a function over independent draws. The standard error falls roughly as one over the square root of sample count." `book/chapter-plans/monte-carlo.md`: "Relate sample means and uncertainty to draw count. Policy-gradients estimates a derivative."
- **Length.** The owner wants a short page: about 800 to 1,200 words of body, on the TinyCLIP path. `graph.ts` still says `full` (left unchanged; flag to the coordinator). No old chapter, section ids, interactive figure or `book/exercises/monte-carlo.yaml` text was found.
- **Owns:** the sample-mean estimator, its law of large numbers, standard error, the normal interval, what dependence and heavy tails do to them.
- **Link, do not repeat:** E f(Z) and unbiasedness of a batch mean (`expectation`); Var of sums, the equicorrelated formula, Chebyshev, the finite-population factor (`variance`); how draws are made, replacement, shards (`sampling`); score-function gradients (`policy-gradients`); gradient noise (`sgd`).
- Symbols (not in `book/notation.md`): Z_i draws, Y_i = f(Z_i), mu = E Y, sigma^2 = Var Y, n number of **independent** draws, mu_hat_n the sample mean, s^2 the sample variance, SE = s/sqrt(n). Keep B for pairs in a batch.

**Essence.** The average of f over n i.i.d. draws has mean E f(Z) and standard deviation sigma/sqrt(n); the data estimate that error only through assumptions about the draws.

**Core statement.**
> **Standard error.** If Y_1, ..., Y_n are i.i.d. with mean mu and finite variance sigma^2, their average has mean mu and standard deviation sigma/sqrt(n), which s/sqrt(n) estimates.

**Abstract must state the limit:** the standard error measures variation over redrawing from the same law. It covers neither dependence that was left out of the formula nor a change of law.

## 1. Sections

| # | Title | Establishes | Words |
| --- | --- | --- | --- |
| 1 | Sample-mean estimation | intractable mean, estimator, short history, core statement | 250 |
| 2 | Standard error and normal intervals | assumptions, LLN, SE, CLT, zero-shot accuracy | 350 |
| 3 | Dependent draws in batch losses | exact TinyCLIP-path failure | 300 |
| 4 | Heavy tails and rare large losses | where finite variance fails, and where it holds but n is too small | 250 |
| 5 | Limits, then Check yourself | | 200 |

## 2. Sample-mean estimation

**Problem.** `expectation` defines the population loss or accuracy as E f(Z). The law is unknown or the sum too long, but draws are available.

**Definition** ([Owen, *Monte Carlo theory, methods and examples*, ch. 2](https://artowen.su.domains/mc/Ch-intro.pdf), eq. 2.1, p. 16). mu_hat_n = (1/n) sum_{i=1}^n f(Z_i). It applies to any input type, "it could be an image", as long as f returns a number or vector (p. 16). Second textbook: [Blitzstein and Hwang](https://projects.iq.harvard.edu/stat110/home), Monte Carlo integration, Example 10.2.5, p. 486.

**History** (secondary, from Owen's end notes, pp. 9-10; originals not opened):
- 1908: W. S. Gosset ("Student") simulated with measurements written on cards before finding the analytic t distribution.
- 1940s to early 1950s: the method became prominent in physics problems tied to atomic weapons; the name comes from the Monte Carlo casino.
- 1953: Metropolis et al. introduced the first Markov chain Monte Carlo method, whose draws are dependent.

**TinyCLIP link.** A reported zero-shot accuracy and a mean batch loss are both sample means. Affinity mimicking is defined over a batch ([Wu et al. 2023](https://arxiv.org/pdf/2309.12314), eqs. 1-3, p. 3; see `expectation.md` section 8).

## 3. Standard error and normal intervals

Add the assumptions one at a time (Owen, pp. 16-19):
1. **Same law, E|Y| finite:** mu exists and E mu_hat_n = mu (eq. 2.4).
2. **Independent as well (i.i.d.):** the weak and strong laws of large numbers give mu_hat_n -> mu in probability and almost surely (eqs. 2.2-2.3, p. 16; Blitzstein Theorems 10.2.1-10.2.2, p. 484). Neither says how large n must be.
3. **sigma^2 finite:** E(mu_hat_n - mu)^2 = sigma^2/n (eq. 2.5). Proof: the variance of a sum of uncorrelated terms (`variance`, Corollary 2). One tenth of the error needs 100 times the draws (p. 17). The rate does not depend on the dimension of Z (p. 17); sigma does depend on f.
4. **Estimate sigma:** s^2 = (1/(n-1)) sum (Y_i - mu_hat_n)^2, with E s^2 = sigma^2 for n >= 2 (eqs. 2.6, 2.8, p. 18). SE = s/sqrt(n). Do not write that s itself is unbiased.
5. **Central limit theorem** (Theorem 2.1, p. 19, i.i.d., 0 < sigma^2 < infinity): sqrt(n)(mu_hat_n - mu)/sigma -> N(0,1), also with s in place of sigma (eq. 2.12). So mu_hat_n ± 1.96 SE is an **approximate** 95% interval. Say "approximate": coverage is a limit, and it describes the procedure over repeated samples, not a probability for one computed interval.

**Worked example: zero-shot accuracy.** TinyCLIP ViT-45M/32 trained on LAION-400M has 61.4% ImageNet-1K top-1 (Wu et al., Table 1, p. 6). The ImageNet validation set has 50,000 images ([Recht et al. 2019](https://arxiv.org/pdf/1902.10811), p. 40). **If** its images are modelled as i.i.d. draws and the model and prompts were fixed without them, Y_i is Bernoulli with s ≈ sqrt(0.614 × 0.386), SE = 0.0022 and the interval is 61.4 ± 0.43 points (ours). The paper reports no interval. The conditions are ours, and the paper's training choices were not checked against them.

- Do not use this SE to compare with the teacher's 62.9% (Table 1). Both models see the same images, so the SE belongs to the mean of per-image **differences**, which the table does not give (ours).
- [A, optional] A bounded Y gives a finite-n guarantee: Hoeffding, |mu_hat_n - mu| < sqrt(log(2/delta)/(2n)) with probability at least 1 - delta for independent Y in [0,1] (Owen Theorem 2.2, p. 36). At n = 50,000 and delta = 0.05 this is 0.61 points (ours).

**Evidence that SE is not total error.** Recht et al. built new test sets following the original procedure. On ImageNet the best model fell from 83% to 72% top-1 (p. 7), far more than 95% intervals of at most ±1 point on 10,000 images explain (p. 3). They propose that the new sets are harder (p. 2). No TinyCLIP measurement is implied.

## 4. Dependent draws in batch losses (main example)

**Set-up** (ours, the toy of `expectation.md` section 8 and `variance.md` section 9). Concepts a (probability 3/4) and b (1/4). Each batch has B = 2 i.i.d. image-caption pairs; student logit ln 3 for matching concepts and 0 otherwise, teacher ln 9 or 0; affinity loss, image-to-text direction. Draw n independent batches, giving 2n row losses.

**What happens.** The two rows of a batch are always equal. A batch mean is ln 2 = 0.6931 (same concept, probability 5/8) or 0.3975 (different, 3/8). So mu = 0.5823 and sd = 0.1431.

- **Correct:** n i.i.d. batch means, SE = s_batch/sqrt(n) ≈ 0.1431/sqrt(n).
- **Wrong:** treat 2n rows as i.i.d., SE ≈ 0.1431/sqrt(2n). The mean is unchanged and unbiased, but the SE is too small by a factor sqrt(2). Exactly, SE_rows = SE_batch × sqrt((n-1)/(2n-1)).

**Exact coverage** of mean ± 1.96 SE (ours, binomial sum over the number of same-concept batches):

| n batches | SE over batches | SE over rows |
| --- | --- | --- |
| 30 | 94.2% | 86.8% |
| 100 | 95.0% | 81.8% |
| 1,000 | 95.0% | 83.0% |
| 10,000 | 95.0% | 83.4% |
| limit | 95% | 2 Phi(1.96/sqrt 2) - 1 = 83.4% |

More batches do not repair it. Coverage is jagged in n because the mean takes values on a lattice.

**Larger batch** (ours). At B = 8 the variance of a batch mean is 3.83 times (row variance)/8, so for many batches a nominal 95% row interval covers about 68%. This is an asymptotic value, computed from exact moments. Row correlation here is 0.404, smaller than at B = 2, yet the understatement is larger, because B also enters (`variance`, Theorem 2). Claim nothing about TinyCLIP's batch of 32,768: no row correlation was measured.

**Rule to state.** Compute the SE over the units that are independent: here batches with freshly drawn pairs, not rows. Independent images are not enough, since each row's softmax contains the other captions. Assumes fixed parameters; during training successive batch losses come from different models (ours).

Other dependence, one sentence each with a link: shard reading and finite pools (`sampling`); antithetic pairs are dependent on purpose and their SE is computed over pair averages ([Owen ch. 8](https://artowen.su.domains/mc/Ch-var-basic.pdf), p. 8), the same "average within the group first" rule; correlated draws can fail to average out at all, rho sigma^2 floor (`variance`).

## 5. Heavy tails and rare large losses

**When the assumptions fail** (Owen section 2.8, pp. 32-34):
- E|Y| infinite: there is no finite mean to estimate (St. Petersburg, p. 32).
- Mean finite, variance infinite: the law of large numbers still holds, but the sqrt(n) rate and the CLT interval are lost (p. 34).
- Exact example: the average of two independent standard Cauchy variables is again standard Cauchy ([Grinstead and Snell](https://math.dartmouth.edu/~prob/prob/prob.pdf), p. 303), and likewise for n. Averaging does not concentrate it. Cauchy has no mean.
- A finite sample cannot establish that a moment exists (p. 34).

**What TinyCLIP's loss rules out** (ours). Cosine similarities lie in [-1, 1] and the distillation inverse temperature is 50 ([supplement](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf), p. 1, Appendix A). So a logit gap is at most 100, and a row's affinity loss is at most 100 + log B ≤ 110.4 at B = 32,768. A bounded variable has all moments. The affinity loss therefore **cannot** have infinite variance. Do not call it heavy-tailed.

**Bounded but rare and large** (ours, hypothetical values, not measured). Let a row loss be 0.5 with probability 0.999 and 50.5 with probability 0.001, rows i.i.d. (assume this directly; it is not a softmax batch). Then mu = 0.55, sigma = 1.58.

| n | P(no large value drawn) | exact coverage of mean ± 1.96 SE | sigma/sqrt(n) |
| --- | --- | --- | --- |
| 1,000 | 36.8% | 63.2% | 0.050 |
| 10,000 | 0.0045% | 92.6% | 0.0158 |

With no large value in the sample, the estimate is 0.5, s = 0 and the reported SE is **zero**. Finite variance makes the CLT true in the limit and says nothing about this n. Owen's zero-successes advice: for 0 events in n i.i.d. trials, an approximate 95% upper bound on their probability is 3/n (p. 23). Do not print SE = 0 as certainty.

## 6. Limits and Check yourself

**Limits.** SE is not bias (a biased sampler or a different law gives a precise wrong number); reused test data breaks "f fixed independently of the draws"; s estimates sigma poorly under strong skew; s^2 itself needs E Y^4 for an n^(-1/2) error (Owen p. 35); a ratio of two sample means needs its own variance (not developed).

**Questions** (answers ours).
1. sigma = 2, n = 400: SE? n for a quarter of it? (0.1; 6,400.)
2. Each of 1,000 images is logged twice and the SE is computed over 2,000 rows. What is wrong? (Too small by about sqrt 2; 1,000 independent values.)
3. New setting, using the main result: a model gets 90% on 2,500 i.i.d. questions. Approximate 95% interval? (SE = 0.006; 90 ± 1.18 points.)
4. The same 2,500 questions come in 250 i.i.d. passages of 10. What should be averaged to get the SE? (The 250 passage scores, equal size; SE = s of those scores / sqrt(250).)
5. All 1,000 draws of a loss equal 0.5. Is the population mean 0.5? (No conclusion; see section 5. A large value of probability below about 3/1000 is compatible.)

## 7. Figures (ours, so no third-party licence applies)

1. `figures/monte-carlo/row-coverage.webp` (40 KB). Caption: "Exact coverage of the nominal 95% interval for the two-pair batch toy. A standard error over batches stays near 95%; one over rows, which are duplicated within each batch, stays near 83% however many batches are drawn." Alt: "Coverage against number of batches: a solid line near 0.95 and a dashed line near 0.83."
2. `figures/monte-carlo/rare-loss.webp` (23 KB). Caption: "Exact distribution of the sample mean when a loss is 50.5 with probability 0.001 and 0.5 otherwise; the true mean is 0.55. With 1,000 draws the estimate is 0.5, with zero sample variance, 36.8% of the time." Alt: "Two bar charts of the sample mean, skewed at n = 1,000 and nearly symmetric at n = 10,000."

Figure 1 is essential; figure 2 may go if the page runs long. No source figure is used: Owen's chapters forbid redistribution without permission, so take no figure from them. Legibility was checked from the rendered files, not in the app at 390 px.

## 8. Sources, and what could not be verified

| Source | Local | Used for |
| --- | --- | --- |
| [Owen, ch. 2](https://artowen.su.domains/mc/Ch-intro.pdf) | `library/papers/mcbook/`, text `ch-intro` | estimator, SE, CLT, failures, history |
| [Owen, ch. 8](https://artowen.su.domains/mc/Ch-var-basic.pdf) | text `ch-var-basic` | SE with dependent pairs |
| Blitzstein and Hwang | vault; text `introduction-to-probability-...` | LLN, CLT (p. 488), Monte Carlo (second textbook) |
| Grinstead and Snell (GNU FDL) | vault; text `grinstead-...` | Cauchy averages |
| [Recht et al. 2019](https://arxiv.org/pdf/1902.10811) | `library/papers/recht19/` | test-set size, distribution shift |
| [Wu et al., TinyCLIP](https://arxiv.org/pdf/2309.12314) and supplement | `library/papers/tiny/`, `library/papers/tiny-supp/` | loss, Table 1, temperature |

Gaps:
- Original works by Student, Metropolis and Ulam, and Metropolis et al. were not opened. Do not write "first" beyond what Owen states for MCMC.
- TinyCLIP reports no error bars in the pages read, and the whole paper was not searched exhaustively. Its ImageNet evaluation count is taken from the standard split (Recht p. 40), not from the TinyCLIP paper or code.
- The bound 100 + log B assumes the released setting matches the supplement's fixed 1/tau = 50 for normalised embeddings; the code was not reopened for this pack.
- The B = 8 coverage is asymptotic, not an exact finite-n value.
