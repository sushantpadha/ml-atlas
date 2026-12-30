---
title: "GPT"
part: 3
tier: full
status: published
map-parent: block
question: "How can a transformer define a probability for a whole text, learn it without labels and then produce text?"
essence: "A transformer whose mask lets each position read only itself and earlier tokens computes every next-token distribution of a sequence in one pass. For any parameters their product is a normalised distribution over fixed-length sequences with a given first token, so maximum likelihood on raw text becomes one classification per position."
graph-edges:
  needs: [block, tokens, embeddings, masks]
  sameIdea:
    - { to: recipe, why: "A transformer fills the model slot of the recipe and next-token cross-entropy the loss slot." }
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
- shift: Causal masking and shifted targets (main result)
- score: Training on shifted sequences
- size: The GPT architecture and its size
- masked-lm: Masked language modelling
- write: Generation by ancestral sampling
- mode: The most probable sequence
- prompting: Prompting and in-context learning
- limits: Limits and open questions

## Appendix

- appendix-termination: termination of generated sequences
- appendix-corruption: corruption in BERT
- appendix-data: training data of GPT-1 and GPT-3

## Left to other chapters

- cross-entropy: the split of expected log loss into entropy and KL divergence
- masks: building the mask and its cost
- decoding: choosing an output by search or by a decision rule
- bert: training on hidden tokens with context from both sides
- kv-cache: fast generation by reusing keys and values
- contamination: test questions that appear in pre-training data
- block: the block that is stacked
