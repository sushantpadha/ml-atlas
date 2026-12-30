---
title: "Policy gradients"
part: 7
tier: full
status: reviewed
map-parent: reward-models
question: "How can a sampled response change the probability of future responses?"
essence: "The score-function estimator weights the gradient of log response probability by a reward or advantage."
graph-edges:
  needs: [gradients, monte-carlo, gpt]
  sameIdea:
    - { to: bias-variance-tradeoff, why: "Baselines lower the variance of a gradient that is right on average." }
    - { to: sft, why: "A policy gradient step is fine-tuning on your own samples, weighted by how good they were." }
    - { to: mle, why: "Both follow the gradient of a log probability. Here each term carries a weight that can be negative." }
research:
  pack: false
  sources: [backtobasics, ppo]
---

## Topics

- wall: Rewards on sampled responses
- three: The score-function estimator
- baseline: Baselines and variance
- hold: Interpretation and limits

## Old plan, to trim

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
