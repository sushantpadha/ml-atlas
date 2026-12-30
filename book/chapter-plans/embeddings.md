---
title: "Embeddings"
part: 3
tier: full
status: reviewed
tour: true
map-parent: tokens
question: "How does a discrete token become a vector a network can use?"
essence: "An embedding lookup selects a learned vector for each token id. Image patches can use a learned linear projection."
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
- product: One-hot multiplication and gradients
- patches: Linear patch projection
- weigh: Parameter count and weight tying
- limits: One vector for each token

## Old plan, to trim

**Essence.** A token id is a name, so a network must begin with one free vector per name. When a score is an inner product of two such vectors, training fits a rank-$d$ factorisation of a table of log co-occurrence statistics, and tokens used in similar contexts receive similar vectors.

**Question.** How does a string become vectors, and why should those vectors come to mean anything?

**Main result.** Score "token $v$ follows $u$" by $e_u^\top w_v$ and train softmax cross-entropy. If $d$ does not restrict the score matrix, the optimum is $\log p(v\mid u)+c_u$. With $k$ negative samples from the unigram distribution, it is $\mathrm{PMI}(u,v)-\log k$ (Levy and Goldberg). Proof: treat each score as free and set its derivative to zero, giving $x=\log(a/b)$ for $a\log\sigma(x)+b\log\sigma(-x)$. With smaller $d$ the result is a weighted low-rank fit. Unseen pairs send the optimum to $-\infty$.

**Sections.**
1. Introduction and history: Bengio et al. (2003), word2vec (2013), subwords (2016).
2. Segmentation and the vocabulary: characters, words and subwords trade sequence length against vocabulary size and rare units.
3. Byte pair encoding: the merge algorithm, worked by hand, fixes the ids.
4. The embedding matrix: ids carry no order, so use one-hot vectors. Lookup is a matrix product, and the gradient reaches only the rows present.
5. Embeddings as factorised co-occurrence: the main result, then a small SVD example.
6. Geometry and analogies: what the factorisation predicts about neighbours.
7. The output matrix and weight tying: the same argument at the other end. In a model with no layers, tying forces symmetric scores, which bigrams violate.
8. Continuous inputs: a patch needs a projection and no table.
9. Evidence, then limits: one vector per type, frequency effects, tokeniser failures.

**Appendix.** Unigram segmentation, hierarchical softmax, GloVe and RAND-WALK.

**Neighbours.** Covers `tokens`, `tokenisers`, `bpe`, `word2vec`. `softmax` owns the output rank bottleneck and sampled softmax. `infonce` owns the density-ratio proof for a list of candidates. `vit` owns patch size. `tokenisers` keeps normalisation, byte fallback and unigram models.

**Sources.**
- Murphy (`pml-book`), PDF pp. 735-742, sec. 20.5: LSA, PMI, word2vec, GloVe, RAND-WALK. Also p. 56, sec. 1.5.4.4, for BPE. Bishop 2006 has no treatment.
- `bengio03` pp. 3-6: learned table and motivation. `mikolov13` pp. 2-4, sec. 2: skip-gram and negative sampling.
- `levygoldberg14` pp. 3-5, secs. 3.1-3.3: theorem. Pp. 7-8, sec. 5: tests, where SGNS still wins on analogies.
- `bpe` p. 3, sec. 3.2: algorithm. `unigram` pp. 3-4: comparison.
- `presswolf` pp. 2-5: tying and its evidence.

**Open points.**
- The no-layer softmax result is our bridge from word2vec to language models. Find a published source, probably Elhage et al. (2021), or mark it as ours.
- word2vec samples negatives from the unigram distribution to the power 3/4, which changes the shift. Levy and Goldberg's main formula uses the plain unigram.
- The usual analogy test excludes the query words, which flatters the result. Find the critique.
- Credit BPE compression to Gage (1994), and its use for words to Sennrich et al.
- Do not say a deep transformer's table factorises PMI. The theorem covers the shallow model.
