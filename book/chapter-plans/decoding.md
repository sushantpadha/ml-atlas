---
title: "Decoding"
part: 3
tier: standard
status: reviewed
map-parent: gpt
question: "How does a language model turn next-token scores into a sequence?"
essence: "A decoder repeatedly selects a token from the next-token distribution and feeds it back as context."
graph-edges:
  needs: [gpt, softmax]
research:
  pack: false
  sources: [gnmt, nucleus]
---

## Topics

- loop: Autoregressive decoding
- tree: Sequence scores and beam search
- goal: Decoding objectives
- cost: Decoding cost and diagnostics

## Old plan, to trim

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
