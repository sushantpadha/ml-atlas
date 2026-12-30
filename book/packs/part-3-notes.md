# Part 3 notes

Results, corrections and page numbers that left a chapter-plan and are in neither the text nor a pack. None was checked again while moving.

## decoding

The text does not have these. `decoder-sampling` covers truncation and temperature.

- Typical sequences: let tokens be independent with probabilities 0.6 and 0.4. The mode costs 0.51 nats per token and a typical draw 0.67 (ours). This assumes independent tokens. A claim about language needs an ergodic theorem.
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
- Mamba-2 relates a state space recurrence to a kind of attention. The relation does not cover every state space model, so state its restriction. `mamba2`, sec. 5, pp. 16-18 (Corollary 5.1 and Theorem 5.2, p. 17). The state matrix must be a scalar times the identity (pp. 16, 34).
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
