---
title: "Tokenisers"
part: 3
tier: standard
status: reviewed
map-parent: tokens
question: "How does raw text become a sequence of model inputs?"
essence: "A tokeniser segments text and maps each segment to an integer id in a fixed vocabulary."
graph-edges:
  needs: [tokens]
  coveredBy: [embeddings]
  sameIdea:
    - { to: entropy, why: "The cost of a cut is the sum of negative log probabilities of its pieces." }
research:
  pack: false
  sources: [sentencepiece, unigram, gpt2, clip]
---

## Topics

- there: Encoding and decoding text
- stages: Normalisation and segmentation
- list: Vocabulary size
- blame: Effects of segmentation on model behaviour

## Old plan, to trim

Check reversibility and vocabulary costs. BPE learns merges.
