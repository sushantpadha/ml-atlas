---
title: "GPT"
part: 3
tier: full
status: reviewed
map-parent: block
question: "How can a transformer generate text one token at a time?"
essence: "GPT trains a causal decoder to predict the next token from previous tokens."
graph-edges:
  needs: [block, tokens, embeddings, masks]
  sameIdea:
    - { to: recipe, why: "The same three slots. A transformer fills the model and next token cross-entropy fills the loss." }
    - { to: discriminative-generative, why: "A generative model of text built from one discriminative question per token." }
    - { to: nearest-neighbours, why: "A language model can look up similar contexts and mix in what came next." }
    - { to: mle, why: "Next token training is maximum likelihood, split by the chain rule." }
research:
  pack: true
  sources: [gpt1, gpt2, gpt3, gpt2code]
---

## Topics

- chain: Likelihood of a sequence
- history: Markov sources, neural language models and GPT
- likelihood: Autoregressive factorisation and maximum likelihood
- shift: Causal masking and shifted targets
- score: Training on shifted sequences
- size: The GPT architecture and its size
- masked-lm: Masked language modelling
- write: Generation by ancestral sampling
- mode: The most probable sequence
- prompting: Prompting and in-context learning
- limits: Limits and open questions
- appendix-termination: Appendix: termination of generated sequences
- appendix-corruption: Appendix: corruption in BERT
- appendix-data: Appendix: training data of GPT-1 and GPT-3

## Old plan, to trim

**Essence.** Any distribution over sequences factorises into next-token conditionals. A causal mask lets one network compute all $N$ of them in one pass, so maximum likelihood on raw text becomes ordinary classification with $N$ labels per sequence.

**Question.** How can a transformer define a probability for a whole text, learn it without labels and then produce text?

**Main result.** If output $t$ depends only on $x_{\le t}$, the softmax outputs $p_\theta(x_{t+1}\mid x_{\le t})$ multiply to a normalised distribution over sequences of fixed length, for every $\theta$, once the first token is fixed. Normalisation follows by summing from the last token backwards. One pass on shifted input gives the exact log-likelihood, and its expected negative is $H(p)+\mathrm{KL}(p\Vert p_\theta)$. For the population loss and a large enough model, the minimum is the true conditional on every prefix that can occur. Causality follows by induction over layers, since masked attention, per-token MLPs and per-token norms each preserve it. Sampling token by token then draws exactly from $p_\theta$.

**Sections.**
1. Introduction and history: Shannon, n-grams, neural and recurrent models, GPT-1 to GPT-3.
2. The chain rule and maximum likelihood: the objective, before any architecture.
3. Causal masking: the leak without it, the triangle, the main result.
4. Training on shifted sequences: loss, teacher forcing, perplexity, a worked example.
5. The GPT architecture: embeddings, blocks, output matrix, parameter count.
6. Masked language modelling: BERT gives up the factorisation for two-sided context. What each can compute.
7. Generation as ancestral sampling: exact, but errors feed back.
8. The most probable sequence: why the mode is a different goal. The empty-translation result is the evidence. Link to `decoding`.
9. Prompting and in-context learning: tasks as conditionals, with GPT-2 and GPT-3 evidence.
10. Limits: contamination, likelihood against usefulness, order of factorisation.

**Appendix.** Termination and distributions over all finite strings, BERT's 80/10/10 corruption, dataset details.

**Neighbours.** Covers `bert` and should take the core of `masks`. Make `decoding` its own survey, covering `decoder-sampling`: its subject is choosing from a known distribution (beam search, temperature, truncation, minimum Bayes risk), a separate argument with its own literature. If that is rejected, sections 7 and 8 grow. `cross-entropy` owns the KL identity, `chinchilla` scaling, `kv-cache` fast generation.

**Sources.**
- Murphy, PDF p. 539, sec. 15.2.4: teacher forcing. Pp. 567-574, sec. 15.7: BERT and causal models. P. 131, sec. 3.6.1.2: Markov models. Bishop, sec. 13.1: Markov models only.
- `bengio03`: neural language model. `gpt1` p. 3, sec. 3.1. `gpt2` pp. 2-5 and 8-9 (overlap). `gpt3` few-shot sections.
- `bert` pp. 4 and 12: objective and corruption.
- `catemptytongue` p. 3, table 1: exact search returns the empty translation for 51.8% of sentences. `nucleus` pp. 5-7, sec. 4.3.

**Packed.** `.sources/packs/gpt.md` settles the open points.
- The product is a distribution over finite strings exactly when the model stops with probability one (Du et al. 2023). A softmax model with a finite window always does.
- Section 3 uses the pack's two-token model. Its eight text probabilities sum to 1, and to 1.269 when the mask is removed.
- Cho withdrew the claim that BERT is a Markov random field. BERT's conditionals need not come from one joint distribution.
- The measured cost of exposure bias was small in one careful study, and its usual remedy, scheduled sampling, is inconsistent.
- The old `bert` page overstates why some chosen tokens stay unchanged. The measured effect is small.

## Old frame lines that differ, to trim

**Main result.** If output $t$ depends only on $x_{\le t}$, the softmax outputs $p_\theta(x_{t+1}\mid x_{\le t})$ multiply to a normalised distribution over sequences of fixed length, for every $\theta$. Normalisation follows by summing from the last token backwards. One pass on shifted input gives the exact log-likelihood, and its expected negative is $H(p)+\mathrm{KL}(p\Vert p_\theta)$. The minimum is the true conditional. Causality follows by induction over layers, since masked attention, per-token MLPs and per-token norms each preserve it. Sampling token by token then draws exactly from $p_\theta$.

**Open points.**
- The result needs fixed length or an end token reached with probability one. Find a source for the second case.
- "Teacher forcing causes exposure bias" is disputed. The maximum-likelihood objective is still consistent.
- BERT's conditionals need not come from one joint distribution. Check Wang and Cho (2019) and their correction before citing.
- The empty-translation result concerns one translation model. Do not extend it to all language models.
- Shannon's papers were not opened.
