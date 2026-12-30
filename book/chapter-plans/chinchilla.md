---
title: "Chinchilla compute allocation"
part: 7
tier: standard
status: reviewed
map-parent: kaplan-scaling
question: "Why did later scaling work favor more training tokens per parameter?"
essence: "Under its compute budget and assumptions, a smaller model trained on more tokens achieved lower loss."
graph-edges:
  needs: [kaplan-scaling]
  sameIdea:
    - { to: double-descent, why: "Both ask about size against data. One fixes the data and the other fixes the compute." }
    - { to: bias-variance-tradeoff, why: "Two penalties pull in opposite directions and the best size balances them." }
  replaced:
    - { to: kaplan-scaling, why: "Compute-optimal Chinchilla scaling found that tokens should grow roughly proportionally with parameters, revising Kaplan's parameter-heavy rule.", source: chinchilla }
research:
  pack: false
  sources: [chinchilla, chinchillafit, kaplan, llama3, porian, pearce]
---

## Topics

- twins: Chinchilla and Gopher
- methods: Three estimates of the best split
- valley: Compute-optimal size under a fixed budget
- why: Why the two studies disagreed
- refit: The constant, the data and the cost of use

## Old plan, to trim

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
