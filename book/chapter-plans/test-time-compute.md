---
title: "Test-time compute"
part: 7
tier: standard
status: reviewed
map-parent: search
question: "What can extra inference compute buy after training stops?"
essence: "More samples, verification or search can improve a fixed model's answer within a latency and cost budget."
graph-edges:
  needs: [self-consistency, search]
  sameIdea:
    - { to: scaling-after-chinchilla, why: "Both trade work done once in training against work done for every answer." }
research:
  pack: false
  sources: [testtime, monkeys, gsm8k, selfconsistency, schaeffer-monkeys]
---

## Topics

- after: Computation after training
- where: Coverage over questions of mixed difficulty
- select: Choosing the answer
- budget: Dividing a budget
- effort-cost: Comparing effort settings
- trade: Test-time compute against a larger model

## Old plan, to trim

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
