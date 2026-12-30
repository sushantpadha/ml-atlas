---
title: "Embeddings"
part: 3
tier: full
status: published
tour: true
map-parent: tokens
question: "How does a discrete token become a vector a network can use?"
essence: "An embedding table gives every token its own learned row of numbers, so no token's vector constrains another's. Reading a row is a product with a one-hot vector, so through the lookup a row receives the sum of the gradients at every position that holds its token."
graph-edges:
  needs: [tokens, matmul, shapes]
  sameIdea:
    - { to: matmul, why: "A lookup is a product with a one-hot row." }
    - { to: word2vec, why: "Both learn one row of features per vocabulary entry." }
research:
  pack: false
  sources: [torchembedding, tying, vit, gpt2, gpt1]
---

## Topics

- number: From indices to learned vectors
- lookup: Embedding lookup
- product: One-hot multiplication and gradients (main result)
- patches: Linear patch projection
- weigh: Parameter count and weight tying
- limits: One vector for each token

## Left to other chapters

- tokens: cutting input into ids and patches
- positions: telling apart two occurrences of one token
- attention: letting the neighbouring tokens change what a token's row means
- gpt: the parameter count of a whole language model
- softmax: the gradient of the output softmax, and the rank limit of the output layer
- word2vec: learning word vectors by predicting nearby words
- vit: the cost of the patch size
