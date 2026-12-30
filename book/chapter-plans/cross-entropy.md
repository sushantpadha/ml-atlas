---
title: "Cross-entropy"
part: 0
tier: full
status: reviewed
tour: true
map-parent: entropy
question: "How costly is it to predict distribution q when outcomes follow p?"
essence: "Cross-entropy is the expected negative log probability assigned by q to outcomes drawn from p."
graph-edges:
  needs: [entropy]
research:
  pack: true
  sources: [gneiting07, dawid-local, parry12, shannon48, bishop, murphy, ssbd, stats311, deletang23, hui-belkin]
---

## Topics

- problem: Loss functions for probabilistic forecasts
- history: Entropy and scoring rules from 1948 to 2012
- proper: Proper scoring rules
- decomposition: The cross-entropy decomposition
- locality: Characterisation of the logarithmic score
- coding: Entropy and optimal code lengths
- likelihood: Maximum likelihood as KL projection
- conditional: Conditional models and misspecification
- direction: Direction and support of the divergence
- finite: Finite samples and MAP estimation
- alternatives: Alternative scoring rules
- evidence: Evidence from compression and classification
- limits: Limits and open questions
- proof-locality: Appendix: Proof of the locality theorem
- densities: Appendix: Densities and differential entropy
- axioms: Appendix: Shannon's axioms
- information: Appendix: Mutual information

## Old plan, to trim

**Essence.** The log loss charges a forecast q the amount -log q(x) when x occurs. Its mean under p equals H(p) + KL(p||q), so minimising it over a model family finds the member closest to p in KL when a minimiser exists, and no choice of q can go below H(p).

**Question.** The student can fit a line by squared error, but cannot say what loss a predicted distribution deserves, or what a fitted model estimates when the family is wrong.

**Main result.** For p, q on a countable set with H(p) finite, E_p[-log q(X)] = H(p) + KL(p||q) >= H(p), with equality iff q = p. It is infinite if q(x) = 0 where p(x) > 0. Proof: add and subtract log p, then use log u <= u - 1. Corollary for discrete outcomes: with p the empirical distribution, maximum likelihood is KL projection onto the family. For densities, state it through the expected loss.

**Sections.**
1. *Introduction and history.* Fisher's likelihood, Shannon's entropy, Good's log score, Kullback and Leibler.
2. *Scoring a probabilistic forecast.* Linear score q(x) is the natural first proposal and rewards overconfidence. Asking for honesty and locality leads to the logarithm.
3. *Entropy as the least expected cost.* Gives the floor a meaning: code lengths, Kraft's inequality, the bound within one bit.
4. *The decomposition and Gibbs' inequality.* Main result. The excess over the floor is KL.
5. *Maximum likelihood as KL projection.* Replaces p by data. Gaussian noise gives squared error, Bernoulli gives the logistic loss.
6. *Conditional models and misspecification.* Averages over inputs. The limit is the KL-closest member, not the truth.
7. *Direction and support of KL.* Projection has a direction: forward covers mass, reverse seeks modes.
8. *Finite samples and priors.* The empirical minimiser can assign zero to unseen events. A prior adds a penalty (MAP).
9. *Evidence.* Perplexity, compression by language models, squared loss as rival.
10. *Limits.* Unbounded loss, label noise, densities.

**Appendix.** Proof that locality forces the logarithm, differential entropy, Shannon's axioms, mutual information.

**Neighbours.** `logistic` owns calibration and proper scoring for binary fits. `softmax` owns logits, p - t and label smoothing. `ridge` owns the Gaussian prior. `reverse-kl` owns constrained fits. Covers `entropy` and `kl` fully, `priors-map` briefly. `mle` needs its own survey for consistency, Fisher information, efficiency and sandwich variance.

**Sources.**
- Murphy `pml-book`, 4.2.2 p. 138, 6.1.2 p. 239, 6.2.5-6.2.6 pp. 245-246: derivation and direction.
- Bishop `bishop-web`, 1.6-1.6.1 pp. 68-77: coding and KL.
- Shalev-Shwartz and Ben-David `understanding-...`, 24.1.2 p. 345: the decomposition as true risk.
- `shannon48`, Theorem 2 p. 11, Theorem 9 p. 16: original.
- `gneiting07`, p. 8: theory, log score as the proper local score, failure of the linear score.
- `deletang23`, pp. 1-3: later test through compression.
- `hui-belkin`, pp. 1-2: squared loss is competitive (22 of 28 tasks).

**Packed.** `.sources/packs/cross-entropy.md` settles the open points.
- With three or more outcomes and positive forecasts, a finite local score is proper exactly when it is a_x - lambda log q(x) with lambda >= 0, and strictly proper when lambda > 0. The pack's proof assumes no smoothness, and the coordinator checked it. For countably many outcomes p and q differ in two places only, so the same proof applies when the expected losses are finite.
- Cite Table 1 of `deletang23`, whose abstract gives different numbers.
- "22 of 28" in `hui-belkin` means better or equal, with the loss rescaled at 42 or more classes.

## Old frame lines that differ, to trim

Pages are PDF pages, as printed by `tools/sources.py page`. Names in backticks after a source are its text name there. "Ours" marks a standard step or number computed for this frame. "Not opened" marks a source named from memory.

**Essence.** The log loss charges a forecast q the amount -log q(x) when x occurs. Its mean under p equals H(p) + KL(p||q), so minimising it over a model family finds the member closest to p in KL, and no choice of q can go below H(p).

**Main result.** For p, q on a countable set with H(p) finite, E_p[-log q(X)] = H(p) + KL(p||q) >= H(p), with equality iff q = p. It is infinite if q(x) = 0 where p(x) > 0. Proof: add and subtract log p, then use log u <= u - 1. Corollary: with p the empirical distribution, maximum likelihood is KL projection onto the family.

**Open points.**
- Locality theorem: check Bernardo's conditions. It is empty for two outcomes, where every score is local, so state it for three or more.
- Kullback and Leibler (1951), Good (1952) and White (1982) were not opened. Credit for "cross-entropy" as a name is unverified.
- Hui and Belkin rescale the squared loss for many classes. Report that with the count.
- Likely mistakes: calling KL a distance, calling training loss an estimate of H(p), mixing bits with nats.
