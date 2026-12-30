---
title: "Training compute by year"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "What does a training compute timeline measure?"
essence: "It estimates total arithmetic used in selected training runs and must state its estimation method and uncertainty."
graph-edges:
  needs: [roofline]
  sameIdea:
    - { to: kaplan-scaling, why: "The same count of six operations per weight per token is the horizontal axis of a scaling law." }
research:
  pack: false
  sources: [computetrends, patterson, gpt3, epochgrowth, epochtrends, epochconfidence, llama3, llamacard, h100, alexnet]
---

## Topics

- count: Definition and history
- two: Two estimates of one number
- time: Growth over time

## Old plan, to trim

**Essence.** Training compute counts the operations of a training run, which makes runs on different hardware comparable. The count is usually an estimate, from the model or from the hardware. Its growth splits into spending, hardware and duration, while better algorithms change how much the same count achieves.

**Question.** How can the size of an unpublished training run be estimated, and what share of progress does compute explain?

**Main result.**
- *Two estimators.* $C=6P_{\text{active}}D$ from the model, and $C=ntFu$ from $n$ chips, time $t$, peak $F$ and utilisation $u$. Knowing both determines $u$. In logarithms, errors and growth rates add.
- *When algorithmic progress is one number.* Let $C_i(\ell)$ be the compute that method $i$ needs for loss $\ell$, with strictly decreasing loss curves. The saving $C_0(\ell)/C_1(\ell)$ equals a constant $A$ at every $\ell$ exactly when $L_1(C)=L_0(AC)$, a pure shift in $\log C$. For $L_i=E+k_iC^{-\gamma_i}$ the saving varies as $(\ell-E)^{1/\gamma_1-1/\gamma_0}$, so different exponents make it depend on scale. Proof: invert the curves.

**Sections.**
1. Introduction and history: Amodei and Hernandez (2018), then Sevilla et al. (2022).
2. Definition and scope: final run, operation type, precision, omissions.
3. Estimation from the model: uses `chinchilla`'s count, corrected for sparse and convolutional layers.
4. Estimation from the hardware: utilisation, bounded by the roofline.
5. Agreement: GPT-3, and Llama 3.1 405B with $u\approx0.35$.
6. Growth over time: log-linear regression, and why threefold errors barely move a slope over a decade.
7. Decomposing growth: spending, operations per dollar, duration, utilisation.
8. Power and energy: $E=\bar p\,t\cdot\mathrm{PUE}$, the physical constraint on the same product.
9. Algorithmic progress: second result, then the measurements.
10. Compute and capability: milestones, and why a correlation of dated systems is not a causal effect.
11. Limits: post-training, synthetic data, disclosure.

**Appendix.** AlexNet by layer, regression standard error, cost model, carbon.

**Neighbours.** Covers `algorithmic-progress`, `compute-milestones`, `flops-dollar`, `power`. `chinchilla` owns $6PD$ and allocation, `emergence` thresholds, `test-time-compute` inference.

**Sources.**
- `caqa-6e` pp. 36-37, 90: the end of Dennard scaling. Pp. 515-516: PUE. P. 61: energy per operation. No second textbook.
- `computetrends` pp. 1-6, 16, 24: original dataset, regressions and weaknesses.
- `patterson` pp. 5-6, 18: GPT-3 inputs. `llama3`, `llamacard`.
- `trainingcost` pp. 1-5: cost grows 2.4 times a year (90% interval 2.0 to 2.9).
- `algoprogress` pp. 1-8: compute for fixed performance halves about every 8 months (95% interval 5 to 14).
- `gundlach25` pp. 1-5: tests that figure and finds scale dependence. `epochgrowth`, `epochtrends`: current rates.

**Open points.**
- The two GPT-3 estimates are not independent if OpenAI's 24.6 TFLOP/s was computed from the operation count. Find out. Patterson et al. p. 18 only reports it.
- Regression averages out independent errors, but not a shared bias in $u$ or selection of record runs.
- Halving in 8 months assumes the pure shift. `algoprogress` p. 8 already warns of scale dependence.
- Dividing Epoch's compute growth by cost growth mixes different samples. Treat it as a check only.
- The equivalence is elementary. We did not search for its first statement.
- Dated rates expire, so give the date in the text.
