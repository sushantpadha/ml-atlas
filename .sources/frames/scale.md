# Scale and reinforcement frames

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a step or number computed for this frame. "Not opened" marks a source named from memory. Results shared between these chapters are proved in the first one listed.

### chinchilla

**Essence.** Pretraining loss is well described by a floor plus one power-law penalty for finite size and one for finite data. A compute budget fixes the product of size and data, so the best model balances the two penalties, and small runs can locate that balance for a large one.

**Question.** The student can train a model of given size on given data, but cannot choose either for a fixed budget, or predict the loss before paying.

**Main result.** Let L(P,D) = E + A P^-a + B D^-b with A, B, a, b > 0, and C = 6PD. L has a unique minimiser on the budget, where aA P^-a = bB D^-b. So P* grows as C^(b/(a+b)), D* as C^(a/(a+b)), and L* - E falls as C^(-ab/(a+b)). Proof: at fixed C, L - E is a sum of two exponentials in log P, hence strictly convex.

**Sections.**
1. *Introduction and history.* Hestness 2017, Kaplan 2020, GPT-3, Chinchilla 2022.
2. *Compute of a training run.* Derives C = 6PD and its omissions, which gives the constraint.
3. *Power laws in one variable.* Kaplan's fits. A pure power law has no floor, so size and data need a joint model.
4. *The additive loss model.* Approximation error, finite-data error, entropy floor.
5. *Compute-optimal allocation.* Main result.
6. *Flatness of the optimum.* The second derivative shrinks with L* - E. A factor of two in P costs 0.005 nats at 5.9e23 operations and 0.002 at 3.8e25 (ours, refitted constants). Llama 3 observed this flattening.
7. *Estimating the exponents.* Envelope, isoFLOP and parametric fits, then Gopher against Chinchilla as the test.
8. *Why Kaplan and Chinchilla disagreed.* With the estimators known, the errors can be located.
9. *Other objectives.* Serving cost and repeated data change the constraint, and so the optimum.
10. *From loss to capability.* Loss is predictable, but exact-match accuracy is a nonlinear function of it (emergence).
11. *Limits.* Extrapolation, data quality, no accepted theory of the exponents.

**Appendix.** Attention in the operation count, derivation of the serving crossover, Bahri's four regimes, bootstrap of the refit.

**Neighbours.** Covers `kaplan-scaling`, `scaling-after-chinchilla` and `emergence`. Drop `training-compute`: it measures and dates runs, and should anchor `algorithmic-progress`, `compute-milestones`, `flops-dollar` and `power`. `generalisation` owns the error decomposition. `test-time-compute` owns the exchange with inference.

**Sources.**
- `understanding-...`, 5.2 p. 64: approximation and estimation error. No textbook on hand treats scaling laws. Murphy `pml-book` p. 572 only names the hypothesis.
- `kaplan`, 1.2 pp. 4-5, 6 pp. 14-17, C p. 22: laws, allocation, caveats.
- `chinchilla`, 3 pp. 5-8, D.2 p. 25: original.
- `bahri-scaling`, pp. 1-4: theory of the exponents.
- `chinchillafit`, pp. 1-4: refit. `porian-resolve`, pp. 1-2 and 3.1-3.5, and `pearce-reconcile`, pp. 1-2: the discrepancy.
- `llama3`, 3.2.1 pp. 7-8. `beyondchinchilla`. `dataconstrained`, 3.1 p. 4. `mirage`, 2 pp. 3-4. `emergent`, 5.1 p. 7.

**Open points.**
- The old chapter blames Kaplan's learning rate schedule. That was Hoffmann's hypothesis, and Porian et al. reject it: matching decay changed little, while last-layer cost, warmup and optimiser tuning moved the exponent from 0.84 to 0.50. Pearce and Song blame embedding parameters and small scale. Compare the two accounts.
- Hoffmann's third fit gives exponent 0.46, not 0.50, and the printed constants are rounded. Use the refit, and say it rests on data read from a figure.
- "Twenty tokens per parameter" is not constant in C unless a = b, and Llama 3 implies 41.
- Rosenfeld 2019 and earlier learning-curve work were not opened, so avoid "first".

### policy-gradients

**Essence.** The gradient of an expected reward is the expectation of reward times the gradient of the log probability of what was sampled. It needs no derivative of the reward. All later methods reduce the variance of this estimate or control how far one batch may be trusted.

**Question.** The student can differentiate a loss, but not an expectation over discrete samples whose distribution depends on the parameters.

**Main result.** For a finite-horizon process, a differentiable policy with fixed support and bounded rewards, grad J = E[sum_t grad log pi(a_t|s_t) (Q(s_t,a_t) - b(s_t))] for any b that does not depend on a_t. Proof: write the trajectory probability as a product, so the dynamics drop out of the score. A score has conditional mean zero, which removes past rewards and the baseline.

**Sections.**
1. *Introduction and history.* Learning automata, Williams 1992, Sutton et al. 1999, TRPO, PPO, language models.
2. *The score-function estimator.* One decision, three responses, exact against sampled gradient.
3. *The policy gradient theorem.* Extends it to sequences. For text the state is the prefix and transitions are deterministic.
4. *Variance and baselines.* Unbiased is not enough. Derive the variance-minimising constant, E[|g|^2 R]/E[|g|^2] with g the score. It equals E[R] only in special cases: with pi = (0.8, 0.1, 0.1) and R = (11, 10, 10) it is 10.14 against 10.80 (ours).
5. *Estimating the advantage.* The good baseline is unknown. Critic, temporal-difference residual, GAE, with their bias.
6. *Group baselines.* Repeated sampling of one prompt replaces the critic. Leave-one-out is unbiased, and the group mean scales the gradient by (G-1)/G.
7. *Reusing samples.* The performance-difference identity, importance ratios, and the error from keeping old state frequencies.
8. *Trust regions and PPO.* The improvement bound motivates a KL limit. Clipping is its cheap surrogate.
9. *Evidence.* PPO's ablation, Engstrom's code-level effects, REINFORCE against PPO for language models.
10. *Limits.* Exploration, credit assignment, vanishing gradients at near-deterministic policies.

**Appendix.** Proof of the improvement bound, natural gradient, GAE as a weighted sum, pathwise gradients, discounted infinite horizon.

**Neighbours.** Covers `ppo`. `grpo` should become its own anchor, covering `rlvr` and the core of `r1-generation`. Its argument is different: what a binary checked reward teaches, through mixed groups, normalisation by spread and length, checker errors, and whether RL adds ability or sharpens the base model. This chapter proves only the group-baseline identity. `rlhf` owns the KL-to-reference objective. The KL here is to the previous policy.

**Sources.**
- `suttonbarto`, 2.8 pp. 59-62, 13.1-13.4 pp. 343-352: standard derivation.
- `murphy-rl`, 3.1-3.3 pp. 51-67, 6.2.4 pp. 151-154: second textbook, with the language model case.
- `book___chapter11` (MDP book), Theorem 11.1 p. 53: the finite-horizon form used here.
- `williams92`, Theorems 1-2 pp. 5-8 [OCR]. `sutton99`, pp. 1-3: originals.
- `greensmith04`, Theorems 8-13 pp. 16-19: optimal baselines.
- `trpo`, Theorem 1 pp. 2-3, and `kakade02`, Theorem 4.1 p. 4 [OCR]: the bound. `agarwal-pgtheory`, 4.3 p. 16, Theorem 5.1 p. 18: convergence and vanishing gradients.
- `gae`, p. 5. `ppo`, 3 p. 3. `engstrom-ppo`. `backtobasics`, 2.3 p. 6, 3.2 pp. 8-9: later tests.

**Open points.**
- TRPO's bound assumes gamma < 1, and its constant diverges at gamma = 1, the usual choice for text. Find or derive a finite-horizon version. Text extraction drops epsilon from the constant, so read the page image.
- PPO's clipped objective is a lower bound on the importance-weighted surrogate, not on J.
- Credit: Sutton et al. cite Jaakkola et al. 1995 and independent work by Konda and Tsitsiklis. Kool et al. 2019 (leave-one-out) could not be downloaded.
- Greensmith's theorems concern Markov chains. Derive the independent-sample case directly.

### rlhf

**Essence.** Comparisons identify a reward only up to a shift per prompt. Maximising that reward minus a KL price reweights the reference model by the exponential of the reward. The learned reward is reliable only near the reference, so the distance travelled governs both the gain and the error.

**Question.** The student can maximise a given reward, but has none for "a helpful answer", and does not know why maximising a learned one eventually makes answers worse.

**Main result.** For beta > 0 and finite Z = E_ref[exp(r/beta)], E_pi[r] - beta KL(pi||pi_ref) = beta log Z - beta KL(pi||pi*), with pi* = pi_ref exp(r/beta)/Z. So pi* is the unique maximiser over all distributions. Proof: substitute log pi* and collect terms. Two corollaries organise the chapter. A shift of r by c(x) leaves pi* unchanged, so comparisons determine all that is needed. Inverting the formula gives r up to a shift, which is DPO.

**Sections.**
1. *Introduction and history.* Bradley and Terry, Christiano 2017, Ziegler 2019, Stiennon 2020, InstructGPT 2022.
2. *Supervised fine-tuning and its limit.* Imitation reproduces the demonstrators' mixture and cannot express "worse".
3. *Reward models from comparisons.* Bradley-Terry likelihood, identifiability up to a shift, agreement between judges.
4. *The KL-regularised objective.* Unconstrained maximisation collapses to one answer. Main result, with the three-answer example.
5. *Optimising it.* PPO on r - beta log(pi/pi_ref), and best-of-n as a method without training.
6. *Overoptimisation.* For small distances the proxy gain is sd(r) sqrt(2 KL), and the true gain is that times the correlation of proxy and true reward (ours, second-order expansion). Gao's fits give the turn that follows.
7. *Direct preference optimisation.* The inverse of section 4, and what is lost without fresh samples.
8. *AI feedback.* Replaces the judge, keeps the mathematics.
9. *Evidence.* InstructGPT, DPO against PPO, length bias.
10. *Limits.* Whose preferences, Borda aggregation, intransitivity.

**Appendix.** KL bound for best-of-n, Plackett-Luce rankings, gradient of the DPO loss, IPO, the Bayesian reading.

**Neighbours.** Covers the core of `sft`, `reward-models` and `constitutional`. `dpo` stays a satellite, since its theorem is a corollary here. As a long one it owns displacement, IPO, offline against online data and its own overoptimisation. `policy-gradients` owns PPO, `logistic` the loss, `softmax` the maximum-entropy view, `reverse-kl` mode seeking. This chapter owns best-of-n KL and Goodhart effects for `test-time-compute`.

**Sources.**
- `rlhf-book` (Lambert), 2 pp. 18-20, 5.1 p. 39, 8.1 p. 113, 14 p. 176, 15 p. 183: textbook.
- `murphy-rl`, 6.2.2 pp. 148-149, 6.2.4.10 pp. 154-155: second derivation.
- `christiano17`, 2 pp. 3-5. `ziegler19`, 2 pp. 2-3. `instructgpt`, 3.5 pp. 8-9: originals.
- `korbak-bayes`, pp. 1-3: theory. `siththaranjan`, Theorem 3.1 p. 6: Borda count.
- `overopt`, pp. 2-9. `dpo`, 4 pp. 4-5, A.1 p. 15. `ipo`, 4.2 p. 4. `xu-dpo-ppo`, Theorem 4.1 p. 3. `rafailov-overopt`: tests and rivals.
- `beirami-bon`, Lemma 2.3 and Theorem 3.1 p. 3.

**Open points.**
- Gao et al. use KL = log n - (n-1)/n for best-of-n as exact. Beirami et al. prove it is an upper bound, nearly tight when every response is improbable.
- Gao's "human" is a 6B reward model, its labels are noiseless, and the authors call the null result for the KL penalty sensitive to hyperparameters.
- The tilted form predates RLHF (control as inference). DPO cites earlier work, so credit it there.
- Equality of the DPO and RLHF optima needs Bradley-Terry, full support and unlimited data.
- Bradley and Terry 1952 and Zermelo's earlier model were not opened.

### test-time-compute

**Essence.** With fixed weights, computation can be spent in series, on a longer chain that computes functions a single pass cannot, or in parallel, on many attempts and a rule for choosing one. Parallel accuracy is the chance that a right answer was drawn times the chance that the rule picks it.

**Question.** The student can sample one answer from a model, but cannot predict what a hundred times more computation buys, or which way to spend it.

**Main result.** Let a question have success rate p per independent sample. Coverage is c(n) = E[1 - (1-p)^n], and accuracy is c(n) times the probability of correct selection given that a right answer is present. If the density of p behaves as K p^(b-1) near 0, with b > 0, then 1 - c(n) ~ K Gamma(b) n^-b. Each question improves exponentially fast, but the benchmark improves as a power law. Proof: near 0, (1-p)^n is close to exp(-np), and the integral is a Gamma function. A point mass at p = 0 sets a ceiling.

**Sections.**
1. *Introduction and history.* Game search, chain of thought, verifiers, o1.
2. *Serial computation.* A fixed-depth pass has bounded sequential depth. Written tokens act as memory, with the expressivity theorem and Wei's ablations.
3. *Error along a chain.* Accuracy q^k without recovery, which motivates several attempts.
4. *Coverage under repeated sampling.* Main result.
5. *Selection rules.* The rule fixes the limit as n grows. Voting converges to the mode of the answers, a learned verifier to its highest-scored answer, and only an exact checker follows coverage.
6. *Verifying steps.* Outcome against process scores. Checking prefixes gives (1-(1-g)^m)^k in place of 1-(1-g^k)^m, the case for search.
7. *Allocating a budget.* The marginal gain p(1-p)^n and adaptive allocation.
8. *Exchange with pretraining.* Snell's comparison and its dependence on traffic.
9. *Evidence.* Brown on MATH: 98.4% coverage, about 41% selected.
10. *Trained long chains.* Search inside one sequence, and s1's budget forcing.
11. *Limits.* Tasks without checkers, unfaithful chains, latency.

**Appendix.** Proof of the converse power law, circuit classes, non-monotone voting on mixed difficulty, Tree of Thoughts details.

**Neighbours.** Covers all five listed satellites and the core of `o1-generation`. `rlhf` owns overoptimisation by best-of-n. A `grpo` anchor would own training on these signals. `chinchilla` owns 6PD and serving cost. `gpt` and `decoding` own sampling and temperature.

**Sources.**
- `rlhf-book`, 5.2-5.3 pp. 44-49, 7 pp. 101-111, 9.3 p. 130: textbook.
- `murphy-rl`, 6.2.3.1 p. 149, 6.2.4.11 pp. 155-156: sampling as posterior inference.
- `cot`, 3.3 pp. 5-6. `selfconsistency`, 2. `gsm8k`, 4 and 5.1 pp. 8-10. `verifystep`, 3 p. 7. `tot`: originals.
- `li-serial`, Theorem 3.3 p. 9, and `merrill-cot`, Theorem 2 p. 7: serial theory.
- `schaeffer-monkeys`, Theorems 3.1-3.2 p. 5: the power law. `more-calls`, pp. 5-7: voting.
- `monkeys`, 3-4 pp. 7-10. `testtime`, 3.2 pp. 5-6, 7 pp. 14-15. `huang-selfcorrect`. `s1`: tests.

**Open points.**
- Snell's fourfold saving omits the cost of estimating difficulty, which used 2,048 samples per question (p. 6). The 14 times larger model had the same data, so it was not compute-optimal, and it answered greedily.
- Lightman's process and outcome models had different training sets, which the authors call not directly comparable. Uesato et al. found similar final-answer error for both kinds of supervision.
- Expressivity theorems show that suitable weights exist, not that training finds them. The impossibility side assumes bounded precision and standard circuit conjectures.
- The power law is asymptotic, and a benchmark is a finite set of questions, so it holds only over a range of n.
- The search formula assumes a perfect judge and independent steps.
