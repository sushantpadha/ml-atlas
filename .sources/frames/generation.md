# Generation frames

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a step or number computed for this frame. "Not opened" marks a source named from memory.

### decoding

**Essence.** A model gives a distribution over texts, and returning one text needs a utility. The best output maximises expected utility under the model, which is the most probable text only when nothing but an exact match counts. If the goal is varied text, the output is a draw, and temperature and truncation change the distribution drawn from.

**Question.** The student can evaluate and sample p(y|x), but cannot say which text to return, or why the most probable one may be empty or repetitive.

**Main result.** For a bounded utility u, the best output is argmax_h E_{Y~p}[u(Y,h)]. With u = 1[Y=h] this is the mode, and its expected utility is only p(mode). Proof: the expectation of an indicator is a probability. Example (ours): the empty string has probability 0.10 and ten paraphrases 0.09 each, with utility 0.8 between paraphrases and 0 against the empty string. The mode is empty and scores 0.10. A paraphrase scores 0.74.

**Sections.**
1. *Introduction and history.* Viterbi, beam search, Bayes risk, nucleus sampling.
2. *Decoding as a decision.* Main result. Separates model error from search error.
3. *Searching for the mode.* The oldest utility. Viterbi needs a small state, but here the state is the whole prefix. Greedy and beam search on the two-step tree.
4. *Inadequacy of the mode.* Exact search tests the utility itself: empty translations, length bias and normalisation.
5. *Typical sequences.* Why this is no accident. For independent tokens with probabilities 0.6 and 0.4, the mode costs 0.51 nats per token and a typical draw 0.67 (ours).
6. *Minimum Bayes risk decoding.* Samples replace the mode, as candidates and pseudo-references. Self-consistency is exact match on the final answer.
7. *Temperature.* When a draw is the goal. Tempering tokens is not tempering the sequence, because local normalisers depend on the prefix. On the tree at T = 0.5, A has probability 0.69 by token and 0.58 by sequence (ours). As T falls to 0 these become greedy search and the mode.
8. *Truncation.* Temperature keeps the tail, and a tail of mass e is entered within n steps with probability 1-(1-e)^n. Top-k, nucleus and min-p adapt the cut differently.
9. *Evidence and choice of method.* Holtzman's table, translation, table of tasks and rules.
10. *Limits.* Repetition, metric bias, tuning.

**Appendix.** Hardness of the best string, sampling error of Bayes risk, exact depth-first search, sequence-level tempering by rejection.

**Neighbours.** Covers `decoder-sampling`. `gpt` owns ancestral sampling and only states the empty-translation result explained here. `softmax` owns the maximum-entropy view of temperature, `test-time-compute` voting accuracy and verifiers, `rlhf` best-of-n, `kv-cache` the cost of the loop.

**Sources.**
- `pml-book`, 5.1 pp. 197-199: decision theory. `bishop`, 13.2.5 pp. 649-651: Viterbi. `cs229`, pp. 206-207: sampling rules.
- `kumar-mbr`, pp. 1-3, and `nucleus`, 3 pp. 4-6: originals.
- `chen-rnnrec`, Theorems 8-11 pp. 6-8: hardness. `finlayson-degeneration`, Theorem 1 and Corollary 1 pp. 4-5: truncation.
- `catemptytongue`, pp. 2-5. `eikema-mode`, 4 p. 4, 7 pp. 6-9. `freitag-mbr`, pp. 6-10. `zhang-tradeoff`, 3 pp. 3-4: local against global temperature. `minp-critique`, pp. 1-2: tests.

**Open points.**
- Nucleus sampling only narrowly beats a tuned top-k (HUSE 0.97 against 0.94, p. 7), on GPT-2 Large.
- Eikema's Bayes risk loses to beam search on English-German news (31.5 against 34.9 METEOR, p. 7) and wins mainly with little data.
- Finlayson assumes a bound on the model's underestimation. This does not justify p = 0.9.
- Hardness is proved for ReLU recurrent networks, not transformers.
- Section 5 assumes independent tokens. Language needs an ergodic theorem.
- Not opened: MacKay 4.4 (typicality), Lowerre 1976 (beam search), Goel and Byrne 2000, the min-p paper.

### grpo

**Essence.** A checked answer gives one bit, so for each prompt the gradient of the success rate p is p(1-p) times the difference between the mean scores of right and wrong samples. Everything finer comes from the starting model and its parametrisation.

**Question.** The student can estimate a policy gradient, but cannot say what a reward of 0 or 1 teaches, which prompts teach it, or whether it can add an ability.

**Main result.** Let s = grad log pi(y|x), 0 < p < 1, and D = E[s|right] - E[s|wrong]. Then grad p = p(1-p) D. For G independent answers with a fraction q right, the group update is q(1-q) D^, or sqrt(q(1-q)) D^ after division by the spread, where D^ is the difference of group means. A uniform group gives zero. In expectation the first is (G-1)/G grad p. The second keeps the direction but reweights prompts, and tends to 2 grad arcsin sqrt(p) as G grows. Conditions: evaluated at the sampling policy, summed token scores, no KL term. Proof: E[s] = 0 splits grad p, and given q both groups are independent conditional draws (ours, checked by enumeration at G = 4).

**Sections.**
1. *Introduction and history.* STaR, DeepSeekMath, Tulu 3, R1.
2. *The gradient of a success rate.* Main result, first half.
3. *The ideal update.* Without a parametrisation, the `rlhf` tilt adds 1/beta to the log-odds of p and preserves proportions among right answers. Its limit is the starting model conditioned on success. Zero stays zero, and coverage cannot fall.
4. *Group estimation.* At p = 0.001 and G = 16, 1.6% of groups are mixed.
5. *Normalisation by the spread.* Changes the objective across prompts. At G = 16 it multiplies the weight p(1-p) by 3.7 at p = 0.01 and 1.9 at p = 0.5 (ours).
6. *Normalisation by length.* The effective reward (r-p)/length changes the direction and favours short right and long wrong answers.
7. *The full algorithm.* Clipping, KL term, Dr. GRPO, RLOO, DAPO.
8. *Checker errors.* The limit conditions on acceptance, not truth. Exploits of probability e reach a share e/(e+p): for e = 0.01, 2% at p = 0.5 and half at p = 0.01 (ours).
9. *Evidence.* R1-Zero, 15.6% to 77.9% on AIME 2024.
10. *Sharpening or new ability.* Section 3 against Yue and ProRL.
11. *Limits.* Uncheckable tasks, credit within an answer.

**Appendix.** Finite-group weights, Mroueh's recursions, the KL estimator.

**Neighbours.** Covers `rlvr` and the core of `r1-generation`, which keeps the stages, distillation and cost. `policy-gradients` owns the score identity, group-mean factor and PPO, `rlhf` the tilt and overoptimisation, `test-time-compute` coverage and step rewards.

**Sources.**
- `rlhf-book`, 6.2.8 pp. 72-74, 7.1 pp. 101-103, and `murphy-rl`, 6.2.4 pp. 151-153: textbooks.
- `deepseekmath`, 4.1 pp. 13-15. `tulu3`, 6 pp. 30-34. `r1`, 2 pp. 3-5: originals.
- `mroueh-grpo`, 2-5 pp. 2-9: theory.
- `drgrpo`, 3.1-3.2 pp. 5-8. `dapo`, pp. 3-7. `yue-rlvr`, 3.1 p. 6, 4.1 pp. 8-9. `prorl`, 4 pp. 6-8. `monitoring`, 2-3 pp. 4-9: tests.

**Open points.**
- A limited search found no published finite-group identity. Mroueh's weights use exact p and diverge near 0. Ours never exceed sqrt(G-1).
- Yue trained base models on GSM8K and MATH. ProRL started from an R1-distilled model with varied tasks, and lost coverage on some mathematics. Falling coverage contradicts the ideal update, so its cause must lie elsewhere.
- DeepSeekMath used GRPO with learned reward models, Tulu 3 used PPO, and R1-Zero added a format reward.
- Dr. GRPO also lengthens answers, only less. The base model already uses self-checking words (`drgrpo` p. 4).
- Not opened: STaR, Kool et al.
