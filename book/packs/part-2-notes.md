# Part 2 notes

Results, corrections and page numbers that left a chapter-plan and are in neither the text nor a pack. None was checked again while moving.

## word2vec

The old `embeddings` plan made factorised co-occurrence the main result. The `embeddings` text does not cover it.

- Score "token v follows u" by the inner product e_u . w_v and train softmax cross-entropy. If the width d does not restrict the score matrix, the optimum is log p(v|u) + c_u.
- With k negative samples from the unigram distribution, the optimum is PMI(u,v) - log k (Levy and Goldberg). Proof: treat each score x as free and set the derivative of a log s(x) + b log s(-x) to zero, with s the logistic function. This gives x = log(a/b).
- With a smaller d the result is a weighted low-rank fit. Unseen pairs send the optimum to minus infinity.
- word2vec draws negatives from the unigram distribution to the power 3/4, which changes the shift. Levy and Goldberg's main formula uses the plain unigram.
- The usual analogy test excludes the query words, which flatters the result. Find the critique.
- Do not say that a deep transformer's table factorises PMI. The theorem covers the shallow model.
- In a model with no layers, tying the output matrix to the input table forces symmetric scores, which bigrams violate. This was our bridge from word2vec to language models. Find a published source, perhaps Elhage et al. (2021), or mark it as ours.

Pages:

- `levygoldberg14` pp. 3-5, secs. 3.1-3.3: the theorem. pp. 7-8, sec. 5: tests, where SGNS still wins on analogies.
- `mikolov13` pp. 2-4, sec. 2: skip-gram and negative sampling.
- `pml-book` pp. 735-742, sec. 20.5: LSA, PMI, word2vec, GloVe and RAND-WALK.
