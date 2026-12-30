# Part 7 notes

Details that left the old chapter-plans and are in no chapter text. None of these chapters has a pack. Ids in code are source ids in `book/sources.json`.

## chinchilla

- On the loss law `L = E + A P^-a + B D^-b` with `C = 6PD`: at a fixed `C`, `L - E` is a sum of two exponentials in `log P`, so it is strictly convex and the minimum is unique. At the minimum `L - E` falls as `C^(-ab/(a+b))`.
- On the refitted constants, a factor of two in size costs about 0.005 nats at 5.9e23 operations (in the text) and about 0.002 at 3.8e25 (ours).
- Sources the text does not use: `bahri2021explaining` pp. 1-4, a theory of the exponents. `ssbd` 5.2 p. 64, approximation and estimation error. `murphy` (library text `pml-book`) p. 572 only names the scaling hypothesis. Rosenfeld et al. (2019) and earlier learning-curve work were not opened, so claim no priority.

## training-compute

- With `C = 6PD` from the model and `C = ntFu` from the hardware, errors and growth rates add in logarithms.
- A regression over many runs averages out independent errors. It does not remove a shared bias in the achieved fraction, or the selection of record runs.
- `caqa6`: pp. 36-37 and 90 on the end of Dennard scaling, p. 61 on energy per operation, pp. 515-516 on power usage effectiveness. No second textbook was found.

## algorithmic-progress

From the training-compute plan.

- Let `C_i(l)` be the compute method `i` needs for loss `l`, with strictly decreasing loss curves. The saving `C_0(l)/C_1(l)` equals one constant `A` at every `l` exactly when `L_1(C) = L_0(AC)`, a pure shift in `log C`. For `L_i = E + k_i C^-g_i` the saving varies as `(l-E)^(1/g_1 - 1/g_0)`, so different exponents make it depend on scale. Proof: invert the curves. The result is elementary, and we did not search for its first statement.
- `gundlach2025origin` pp. 1-5 tests the eight-month halving and finds that efficiency gains depend on compute scale.

## flops-dollar

From the training-compute plan.

- `trainingcost` pp. 1-5: the amortised cost of the most compute-intensive training runs grew 2.4 times a year since 2016 (90% interval 2.0 to 2.9). The text quotes Epoch's later figure of 3.5 since 2020.
- Dividing Epoch's compute growth by cost growth mixes different samples. Treat it as a check only.

## policy-gradients

Library text names are given where a source has no id in `book/sources.json`.

- Finite-horizon theorem: for a differentiable policy with fixed support and bounded rewards, `grad J = E[sum_t grad log pi(a_t|s_t) (Q(s_t,a_t) - b(s_t))]` for any `b` that does not depend on `a_t`. The dynamics drop out of the score, and a score has conditional mean zero, which removes past rewards and the baseline. Library `books/book___chapter11.pdf` (an MDP book), Theorem 11.1 p. 53. Textbooks: `incompleteideasrlbook2020` 2.8 pp. 59-62 and 13.1-13.4 pp. 343-352. `murphy2024reinforcement` 3.1-3.3 pp. 51-67 and 6.2.4 pp. 151-154, with the language model case.
- The variance-minimising constant baseline is `E[|g|^2 R] / E[|g|^2]`, with `g` the score. It equals `E[R]` only in special cases: with `pi = (0.8, 0.1, 0.1)` and `R = (11, 10, 10)` it is 10.14 against 10.80 (ours). `jmlrvariance` Theorems 8-13 pp. 16-19 treats optimal baselines for Markov chains, so derive the independent-sample case directly.
- The performance-difference identity and the improvement bound behind a KL limit: `peoplekakadelangford` Theorem 4.1 p. 4 (OCR) and `schulman2015trust` Theorem 1 pp. 2-3. The TRPO bound assumes a discount below 1 and its constant diverges at 1, the usual choice for text, so find or derive a finite-horizon version. Text extraction drops epsilon from the constant; read the page image.
- Convergence, and vanishing gradients at near-deterministic policies: `agarwal2019theory` 4.3 p. 16 and Theorem 5.1 p. 18.
- `engstrom2020implementation`: code-level choices account for part of PPO's gain over TRPO.
- `schulman2015high` p. 5 defines generalised advantage estimation, which the `ppo` text uses without a citation.
- Credit: Sutton et al. cite Jaakkola et al. (1995) and independent work by Konda and Tsitsiklis. Kool et al. (2019), on leave-one-out, could not be downloaded.

## rlhf

- For small distances from the reference, the gain in the learned reward `r` is `sd(r) sqrt(2 KL)`, and the gain in a true reward `g` is `corr(r,g) sd(g) sqrt(2 KL)` (ours, second-order expansion for one prompt, along the optimal tilt, with moments under the reference). The old plan wrote the second as the first times the correlation, which holds only when `r` and `g` have equal spread.
- For best-of-n, `KL <= log n - (n-1)/n`. `overopt` uses this value as exact. `beirami2024theoretical` Lemma 2.3 and Theorem 3.1 p. 3 prove it is an upper bound, nearly tight when every response is improbable.
- With disagreeing labellers, a reward fitted to comparisons ranks by a Borda count: `siththaranjan2023distributional` Theorem 3.1 p. 6.
- RL with a KL penalty as Bayesian inference (control as inference): `korbak2022rl` pp. 1-3. The tilted policy predates RLHF.
- Tests and rivals of DPO against PPO: `azar2023general` 4.2 p. 4 (IPO), `xu2024is` Theorem 4.1 p. 3, `rafailov2024scaling`.
- Textbooks: `rl` 2 pp. 18-20, 5.1 p. 39, 8.1 p. 113, 14 p. 176, 15 p. 183. `murphy2024reinforcement` 6.2.2 pp. 148-149 and 6.2.4.10 pp. 154-155.
- Bradley and Terry (1952), which the `reward-models` text names, and Zermelo's earlier model were not opened.

## grpo

- A checked answer gives one bit. Let `s = grad log pi(y|x)`, `p` the success rate and `D = E[s|right] - E[s|wrong]`. Then `grad p = p(1-p) D`.
- For `G` independent answers with a fraction `q` right and `D^` the difference of the group means, the group update is `q(1-q) D^`, or `sqrt(q(1-q)) D^` after division by the spread. A uniform group gives zero. In expectation the first is `(G-1)/G grad p` (in the text). The second keeps the direction, reweights prompts and tends to `2 grad arcsin sqrt(p)` as `G` grows. Conditions: `0 < p < 1`, independent samples, at the sampling policy, summed token scores, no KL term. Proof: `E[s] = 0` splits `grad p`, and given `q` both groups are independent conditional draws (ours, checked by enumeration at `G = 4`). A limited search found no published finite-group identity.
- At `G = 16`, division by the spread multiplies the weight `p(1-p)` of a prompt by 3.7 at `p = 0.01` and 1.9 at `p = 0.5` (ours). Our weights never exceed `sqrt(G-1)`. `mroueh2025reinforcement` 2-5 pp. 2-9 derives weights from the exact `p`, which diverge near 0.
- Length normalisation gives an effective reward `(r-p)/length`, which changes the direction and favours short right answers and long wrong ones.
- Without a parametrisation, the `rlhf` tilt adds `1/beta` to the log-odds of `p` and keeps the proportions among right answers. Its limit is the starting model conditioned on success. A zero probability stays zero and coverage cannot fall.
- The limit conditions on acceptance, not truth: an exploit that the base model produces with probability `e` reaches a share `e/(e+p)`. For `e = 0.01` that is 2% at `p = 0.5` and half at `p = 0.01` (ours).
- Sharpening or new ability: `yue-rlvr` trained base models on GSM8K and MATH. `liu2025prorl` 4 pp. 6-8 started from an R1-distilled model with varied tasks, and lost coverage on some mathematics. Falling coverage contradicts the ideal update above, so its cause lies elsewhere.
- DeepSeekMath used GRPO with learned reward models.
- Textbooks: `rl` 6.2.8 pp. 72-74 and 7.1 pp. 101-103. `murphy2024reinforcement` 6.2.4 pp. 151-153. STaR and Kool et al. were not opened.

## chain-of-thought

From the test-time-compute plan.

- A fixed-depth pass has bounded sequential depth, and written tokens lift the bound: `li2024chain` Theorem 3.3 p. 9 and `merrill2023expressive` Theorem 2 p. 7. These show that suitable weights exist, not that training finds them. The impossibility side assumes bounded precision and standard circuit conjectures.

## test-time-compute

- The power law needs only the behaviour near zero: if the density of success rates behaves as `K p^(b-1)` there, `1 - c(n)` behaves as `K Gamma(b) n^-b`. It is asymptotic, and a benchmark is a finite set of questions, so it holds only over a range of `n`.
- Over questions of mixed difficulty, majority-vote accuracy need not be monotone in the number of samples: `chen2024are` pp. 5-7.
- Sampling as posterior inference: `murphy2024reinforcement` 6.2.3.1 p. 149 and 6.2.4.11 pp. 155-156. Textbook: `rl` 5.2-5.3 pp. 44-49, 7 pp. 101-111, 9.3 p. 130.

## kv-cache

- `mqa` p. 6, sec. 3.1: for incremental multi-query decoding the ratio of memory accesses to arithmetic is Theta(1/d + n/(dh) + 1/b), against Theta(n/d + 1/b) for multi-head (in the text). Here d is the model width, h the head count, n the length and b the batch.
- `mqa` p. 8, table 1: on WMT14 English-German the development BLEU was 26.7 with multi-head and 26.5 with multi-query attention.
- Open search: the bound b beta / (W + bC) is simple and is probably published, perhaps in the JAX scaling book. It was not found. It ignores overlap, on-chip caches and communication.
