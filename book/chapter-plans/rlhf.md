---
title: "RLHF"
part: 7
tier: standard
status: reviewed
map-parent: ppo
question: "How do demonstrations and human preferences shape a language model?"
essence: "A common pipeline uses SFT, a preference-trained reward model, then policy optimisation with a reference constraint."
graph-edges:
  needs: [sft, reward-models, ppo]
  sameIdea:
    - { to: recipe, why: "Both are only as good as the loss. A learned reward pushed too far stops matching what people want." }
    - { to: reverse-kl, why: "The penalty is a KL from the policy to the reference, the direction that allows dropping modes." }
    - { to: temperature, why: "The best policy is a softmax of the reward with the penalty as its temperature." }
research:
  pack: false
  sources: [instructgpt, overopt, dpo, christiano17, ziegler19, stiennon20]
---

## Topics

- assemble: The three-stage pipeline
- hack: Overoptimisation of the reward model
- leash: The KL-regularised objective

## Old plan, to trim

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
