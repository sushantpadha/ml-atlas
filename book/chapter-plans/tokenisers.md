---
title: "Tokenisers"
part: 3
tier: standard
status: reviewed
map-parent: tokens
question: "How does raw text become a sequence of model inputs?"
essence: "A tokeniser normalises text, cuts it into pieces from a fixed list and gives each piece an integer id. If the pieces join to spell the normalised string, information is lost only in the normalisation or when a piece has no id."
graph-edges:
  needs: [tokens]
  coveredBy: [embeddings]
  sameIdea:
    - { to: entropy, why: "The cost of a cut adds the negative log probability of each piece, and entropy is the average of that quantity over outcomes." }
research:
  pack: false
  sources: [sentencepiece, unigram, gpt2, clip]
---

## Topics

- there: Encoding and decoding text
- stages: Normalisation and segmentation (main result)
- list: Vocabulary size
- blame: Effects of segmentation on model behaviour

## Left to other chapters

- tokens: why pieces with a fallback are the unit for text, and image patches
- bpe: building the list by merging frequent pairs
- embeddings: the embedding table that the ids index
- entropy: what the mean negative log probability measures
