---
title: "Word2vec"
part: 2
tier: standard
status: planned
map-parent: null
question: "How can word vectors encode context from raw text?"
essence: "Word2vec learns a vector for each word by training it to predict, or be predicted by, the words around it. With negative sampling drawn by word frequency and enough dimensions, the best dot product of a word vector and a context vector is their pointwise mutual information minus the logarithm of the number of negatives, which ties the vectors to co-occurrence counts."
graph-edges:
  needs: [matmul, sgd, softmax]
  coveredBy: [embeddings]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Words described by their neighbours
- models: Predicting a word from its context and the context from its word
- negative: Negative sampling in place of the full softmax
- mutual: The pointwise mutual information that negative sampling fits (main result)
- evidence: Similarity and analogy tests
- limits: What vectors from co-occurrence do not capture

## Left to other chapters

- embeddings: the lookup table and its gradients
- softmax: sampled softmax, hierarchical softmax and noise-contrastive estimation
- gpt: predicting the next token of a whole sequence
- rnn: a state that carries context across a sequence
