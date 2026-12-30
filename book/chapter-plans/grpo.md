---
title: "GRPO"
part: 7
tier: full
status: reviewed
map-parent: rlvr
question: "How can policy updates use several responses to one prompt?"
essence: "GRPO compares rewards within a sampled group to form relative advantages, often without a learned value model."
graph-edges:
  needs: [rlhf, rlvr]
  sameIdea:
    - { to: ppo, why: "The same clipped ratio, with the group's average in place of a critic." }
    - { to: batchnorm, why: "Both subtract a mean and divide by a spread computed from the current group." }
research:
  pack: false
  sources: [deepseekmath, drgrpo, backtobasics, r1]
---

## Topics

- critic: A baseline without a critic
- group: Group-relative advantages
- honest: Is the group mean a valid baseline?
- length: Length normalisation and practical limits

## Old plan, to trim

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
