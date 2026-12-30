# Part 3 notes

Results, corrections and page numbers that left a chapter-plan and are in neither the text nor a pack. None was checked again while moving.

## embeddings

The old plan made factorised co-occurrence the main result. The text does not cover it.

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

## decoding

The text does not have these. `decoder-sampling` covers truncation and temperature.

- Typical sequences: let tokens be independent with probabilities 0.6 and 0.4. The mode costs 0.51 nats per token and a typical draw 0.67 (ours). This assumes independent tokens. A claim about language needs an ergodic theorem.
- Temperature on a two-step tree at T = 0.5: token A has probability 0.69 when tempering token by token and 0.58 when tempering whole sequences (ours).
- Minimum Bayes risk with sampling: samples can stand in for the mode, both as candidates and as pseudo-references.
- `eikema-mode`, p. 4 (sec. 4) and pp. 6-9 (sec. 7): minimum Bayes risk loses to beam search on English-German news (31.5 against 34.9 METEOR, p. 7) and wins mainly with little data.
- `finlayson-degeneration`, Theorem 1 and Corollary 1, pp. 4-5: truncation. It assumes a bound on how much the model underestimates. This does not justify p = 0.9.
- `chen-rnnrec`, Theorems 8-11, pp. 6-8: finding the best string is hard. The proof is for ReLU recurrent networks, not transformers.
- `freitag-mbr`, pp. 6-10.
- `zhang-tradeoff`, sec. 3, pp. 3-4: local against global temperature.
- `pml-book`, sec. 5.1, pp. 197-199: decision theory. `bishop`, sec. 13.2.5, pp. 649-651: Viterbi. `cs229`, pp. 206-207: sampling rules.
- Not opened: MacKay sec. 4.4 (typicality), Lowerre 1976 (beam search), Goel and Byrne 2000, the min-p paper.

## linear-attention

The text does not have these. Part of the old plan's material now lives in `state-space-models` and `hybrids`.

- `alman-song`, p. 3, theorems 1.3-1.4: hardness of approximating softmax attention. It assumes SETH, width d of order log n and entries of order sqrt(log n). It is not unconditional.
- `performer`, pp. 3-6, lemmas 1-2: positive random features and their variance.
- Mamba-2 relates a state space recurrence to a kind of attention. The relation does not cover every state space model, so state its restriction. `mamba2`, pp. 13-18 (recheck: the page numbers were shifted when first written).
- `zoology`, pp. 4-8: recall in practice. `lra`: an early benchmark.
- Murphy (`pml-book`), pp. 563-567, sec. 15.6: taxonomy. Bishop, sec. 13.3: linear dynamical systems.

## moe

The text does not have these.

- In the classical mixture likelihood the gradient of the gate score of expert i is g_i - r_i, the prior minus the responsibility. An expert that explains the data better than the others gains more gate weight.
- Modern layers sum gated outputs inside a network, so the 1991 likelihood argument does not transfer directly. Hard selection does the separating.
- The Poisson overflow figures in the text assume independent routing. Real routing is correlated within a sequence, so overflow is worse.
- "Seven times faster" in the Switch paper is time to a fixed quality against T5-Base.
- The scaling limits of Clark et al. come from fixed data and early routers. Look for a later study that revises them.
- `moe-scaling`, pp. 5-10: gains shrink as the base model grows.
- `deepseekv3`, p. 9, eq. 16: balance by adjusting a bias. `gshard`, pp. 4-6.
- Bishop, pp. 692-694, sec. 14.5.3, and Murphy (`pml-book`), pp. 491-494, sec. 13.6.2: the classical model.
