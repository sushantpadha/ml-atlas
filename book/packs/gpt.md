# Source pack: `gpt` (autoregressive language models)

"Ours" marks a derivation or example made for this pack. None is new mathematics: present it as standard and have the finisher check it. Page numbers are "PDF p." of the file in `library/papers/<folder>/paper.pdf`, unless a printed page is named. All PDFs below were opened and read at the pages given, not in full.

## 0. Assignment

- Tier **full**. `src/graph.ts`: title "GPT", question "How can a transformer generate text one token at a time?", idea "GPT trains a causal decoder to predict the next token from previous tokens." Needs `block`, `tokens`, `embeddings`, `masks`.
- Covers `bert` and takes the core of `masks`. `attention.mdx` owns the attention mechanism, softmax derivative and attention cost: give the masked formula and link.
- Neighbours: `decoding` and `decoder-sampling` (choosing from a known distribution), `cross-entropy` (KL identity), `chinchilla` / `kaplan-scaling` (scaling), `kv-cache` (fast generation), `contamination`, `block`, `positions`, `embeddings`, `tokens`/`bpe`, `emergence`.
- Incoming links that rely on this chapter: `softmax` (fixed classes, deep features, s = Wx then softmax), `sequence-kd` (chain rule with EOS), `naive-bayes` (one factor per word, no independence assumed), `discriminative-generative` (generative as a whole, each factor a classifier), `recipe`, `vlm`.

### Essence (from the entry)

Any distribution over sequences factorises into next-token conditionals. A causal mask lets one network compute all N of them in one pass, so maximum likelihood on raw text becomes ordinary classification with N labels per sequence.

**Question.** How can a transformer define a probability for a whole text, learn it without labels and then produce text?

### Corrections to the entry

1. **First token.** The softmax outputs multiply to p(x_2..x_{N+1} | x_1). For a distribution over whole strings, fix x_1 = BOS (never predicted) or give the first token its own distribution.
2. **"The minimum is the true conditional"** needs three qualifiers: the population loss, a model class that contains the conditionals, and only for prefixes of positive probability. On other prefixes the model is unconstrained. On a finite corpus the empirical minimum is the corpus counts, not the truth.
3. **Variable length (open point 1, resolved).** The condition is *tightness*: termination with probability 1. Theorem and proof in 2.3. A sufficient condition is an EOS probability bounded below by terms with a divergent sum; a finite-context softmax model satisfies it automatically.
4. **"Per-token norms preserve causality"** is right for LayerNorm/RMSNorm over the feature axis. Batch norm in training mode, or a norm over the token axis, does not.
5. **Shannon (open point 5).** The 1948 paper was opened (pp. 5-7). The 1951 entropy-of-English paper was not.
6. **Wang and Cho (open point 3, checked).** The claim that BERT is a Markov random field is withdrawn by Cho. Do not cite it as valid.
7. **Exposure bias (open point 2).** Confirmed disputed. Also: the best-known fix, scheduled sampling, is the inconsistent procedure.
8. Open point 4 stands: Stahlberg and Byrne measure translation models only.

## Order of ideas and the sections

1. Introduction and history. A model that answers only "what comes next?" still defines a probability for every text.
2. Chain rule and maximum likelihood: the objective, no architecture. Includes termination (short statement here, proof in appendix). Raises: how to compute all conditionals at once?
3. Causal masking: the leak, the triangle, the main result. Raises: what is the training loss?
4. Training on shifted sequences: loss, teacher forcing, perplexity, worked example.
5. The GPT architecture.
6. Masked language modelling.
7. Generation as ancestral sampling.
8. The most probable sequence (short).
9. Prompting and in-context learning.
10. Limits, open questions, check yourself.

Appendices: termination and distributions over all finite strings; BERT corruption; dataset details.

Suggested core statement (ours): **A sequence model.** A probability for a whole text is a product of next-token probabilities, and a network whose row n reads only tokens 1..n computes all the factors, exactly, in one pass.

## Notation (`book/notation.md`)

B batch, N predicted tokens per sequence, d width, h heads, d_h head width. `notation.md` has no vocabulary symbol and uses V for values: write the vocabulary as 𝒱 with size |𝒱|. Tokens x_n; x_{1:n} = (x_1..x_n); x_1 = BOS. E ∈ R^{|𝒱|×d} token table. z_n ∈ R^{|𝒱|} scores (logits) of row n; p_θ(· | x_{1:n}) = softmax(z_n). Data distribution p, model p_θ. log natural. C = context window (define it).

---

## 1. Introduction and history

**Starting point for the student.** A softmax classifier returns a distribution over a fixed set of classes. Texts are too many to be classes: with |𝒱| = 50,257 and N = 20 there are about 10^94 sequences (ours). The chain rule replaces one choice among |𝒱|^N by N choices among |𝒱|.

**Dated history.**

- **1948, Shannon**, *A mathematical theory of communication* ([reprint](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), PDF pp. 5-7, sections 2-3). A discrete source is a stochastic process emitting symbols with probabilities depending on preceding ones. He builds "series of approximations to English": zero order, letter frequencies, digram, trigram, word unigram, word bigram, and samples each by hand with a book of text or random numbers. This is ancestral sampling from n-gram models. He credits the mathematics to Markov processes (his section 4). His samples have "reasonably good structure out to about twice the range" used to build them (p. 7).
- **n-gram models.** An n-gram model assumes p(x_n | x_{<n}) = p(x_n | x_{n-n'+1:n-1}) for a fixed order n' and estimates tables by counting. Unseen contexts need back-off (Katz 1987) or interpolation (Jelinek and Mercer 1980); both cited through [Bengio et al.](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf), PDF p. 2, originals not opened. Murphy, *Probabilistic ML: an introduction*, sec. 3.6.1.2 (book PDF p. 131) calls these Markov or autoregressive models of order M.
- **2000-2003, neural.** Bengio and Bengio (2000) factorised a joint distribution into conditionals computed by one network (cited in Bengio 2003, PDF p. 4; not opened). **Bengio, Ducharme, Vincent and Jauvin 2003** ([JMLR 3](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf), `bengio03`): each word gets a learned vector, a tanh network reads the last n−1 vectors and a softmax gives the next word; parameters grow linearly in |𝒱| and in the order (PDF p. 6). The "curse of dimensionality": 10 words over 100,000 give 10^50 − 1 free parameters (PDF p. 1). Brown corpus, test perplexity (Table 1, PDF p. 13): best neural 252 (MLP10, **mixed half and half with a trigram**), best n-gram 312 (class-based back-off, 500 classes), deleted-interpolation trigram 336. So 24% and 33% above the neural model. AP News gap 8% (p. 12). Training AP News took 3 weeks on 40 CPUs for 5 epochs (p. 12). Note: this model is still Markov of fixed order; it fixes sharing between similar words, not the finite window.
- **Recurrent models** (Elman 1990; Mikolov et al. 2010) removed the fixed window by carrying a state. Not opened; cite only as context.
- **2017.** The Transformer decoder masks later positions and offsets outputs by one, "ensures that the predictions for position i can depend only on the known outputs at positions less than i" ([Vaswani et al.](https://arxiv.org/pdf/1706.03762), PDF p. 3; masking by −∞ before the softmax, PDF p. 5).
- **2018, GPT-1** ([Radford et al.](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf), `gpt1`): decoder-only transformer pretrained on the language-modelling objective, then fine-tuned per task. Pretrain-then-fine-tune with language models was not new: they cite Dai and Le, and Howard and Ruder (PDF p. 2). Decoder-only transformers came from Liu et al. 2018 (their ref. 34, PDF p. 3; not opened).
- **October 2018, BERT** ([Devlin et al.](https://arxiv.org/pdf/1810.04805)): bidirectional encoder, masked-token objective.
- **2019, GPT-2** ([Radford et al.](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)): larger, no fine-tuning, tasks stated in the text.
- **2020, GPT-3** ([Brown et al.](https://arxiv.org/pdf/2005.14165)): 175 billion parameters, tasks given by examples in the prompt.

Do not write that GPT invented next-word prediction, neural language models or pretraining.

**Questions the chapter answers:** why a product of next-token probabilities is a probability; how one pass trains all factors; what is lost and gained by hiding the future; how to write with the model; why the most probable text is a different goal; how a task becomes a conditional.

---

## 2. The chain rule and maximum likelihood

### 2.1 Factorisation

For any distribution p on 𝒱^N, p(x_1..x_N) = ∏_n p(x_n | x_{1:n−1}), from the definition of conditional probability, wherever the prefix has positive probability. No assumption. GPT-2 states the same, PDF pp. 2-3 eq. (1). Conversely, choose *any* conditionals; does the product define a distribution?

**Theorem 1 (normalisation at fixed length; ours, standard).** Let q(· | x_{1:n}) be a distribution on 𝒱 for every prefix starting at x_1 = BOS. Then P(x_2..x_{N+1}) = ∏_{n=1}^{N} q(x_{n+1} | x_{1:n}) is a distribution on 𝒱^N.

**Proof.** Terms are non-negative. Sum over the last token first; no other factor contains it:

Σ_{x_2..x_{N+1}} ∏_{n≤N} q(x_{n+1}|x_{1:n}) = Σ_{x_2..x_N} [∏_{n<N} q(x_{n+1}|x_{1:n})] Σ_{x_{N+1}} q(x_{N+1}|x_{1:N}) = Σ_{x_2..x_N} ∏_{n<N} q(...).

The inner sum is 1. Induction on N ends at Σ_{x_2} q(x_2|x_1) = 1. ∎

Two consequences (ours): the marginal of the first m tokens is the product of the first m factors (same summation), and the factors are the true conditionals of P. So the network's outputs are not merely scores: they are the conditionals of one joint distribution, for every θ, trained or not.

What makes it work is that the factor for x_{n+1} never reads x_{n+1} or later. Section 3 shows the sum failing when it does.

### 2.2 Maximum likelihood and the KL identity

The loss on one sequence is −log P_θ = −Σ_n log p_θ(x_{n+1} | x_{1:n}).

**Theorem 2.** For data x ~ p on sequences of length N,
E_p[−log p_θ(x)] = H(p) + KL(p ‖ p_θ), and KL(p‖p_θ) = Σ_n E_{x_{1:n}~p} KL( p(·|x_{1:n}) ‖ p_θ(·|x_{1:n}) ).

**Proof.** Add and subtract log p(x). For the second equality write log p/p_θ as a sum over n by the chain rule for both; each term's expectation over x_{n+1} given the prefix is the conditional KL. ∎ (`cross-entropy` owns the identity: give two lines and link.)

Hence the loss is bounded below by the entropy of the data, with equality iff p_θ(·|x_{1:n}) = p(·|x_{1:n}) on every prefix of positive probability. Each prefix is weighted by how often the data produces it: a prefix the data never shows costs nothing however wrong the model is (this is what section 7 needs).

With shared θ and a finite model, training finds the KL-closest member it can, not the truth. With a finite corpus and enough capacity, the minimiser of the empirical loss is q(v|prefix) = count(prefix, v)/count(prefix) (ours, standard), which for a long prefix seen once just copies the corpus.

GPT-2 (PDF p. 3) makes the related remark that a supervised task is the same objective evaluated on a subset of positions, so the global minimum of the unsupervised objective is also a global minimum of the supervised one, "in this slightly toy setting". Practical optimisation is the open part.

### 2.3 Sequences that end (state here; proof here or in the appendix)

Text has no fixed length. Add EOS to the alphabet and stop at the first EOS. A string x of length m gets p(x) = q(EOS|x) ∏_{n≤m} q(x_n|x_{<n}).

This can sum to less than 1 over all finite strings. [Du, Torroba Hennigen, Pimentel, Meister, Eisner and Cotterell, ACL 2023](https://arxiv.org/pdf/2212.10502) (`tight`) call a model **tight** if it produces an infinite sequence with probability 0 (Def. 4.1, PDF p. 6); the name follows Chi (1999) for grammars (not opened). [Welleck et al. 2020](https://arxiv.org/pdf/2002.02492) (`welleck-consist`) call it consistency (Def. 3.1, PDF p. 3).

**Theorem 3 (ours proof of the known result; Du Prop. 4.3 and Thm. 4.7, PDF p. 7; Thm. 4.7 is due to Meister et al. 2022, not opened).** Let A_m = probability that no EOS occurs in the first m draws. Then
Σ_{|x|<m} p(x) + A_m = 1. (★)
Hence Σ_{all finite x} p(x) = 1 − lim A_m: a distribution over strings iff A_m → 0. If q(EOS | prefix) ≥ f(n) at every prefix at the n-th draw with Σ f(n) = ∞, it is tight.

**Proof.** The first m draws either put the first EOS at some draw n ≤ m (a string of length n−1 < m, probability p(x)) or contain no EOS. These events are disjoint and exhaust the outcomes, which is (★). For the condition, A_n = A_{n−1}·(1 − p̃_n), where p̃_n is the average EOS probability over surviving prefixes, p̃_n ≥ f(n). So A_m ≤ ∏_{n≤m}(1 − f(n)) ≤ exp(−Σ_{n≤m} f(n)) → 0. ∎

Exact criterion (Du Thm. 4.7): tight iff p̃_n = 1 for some n, or Σ p̃_n = ∞. It follows from A_m = ∏(1−p̃_n).

**Corollary (ours; the simplest case to state).** A softmax model that reads at most the last C tokens (positions renumbered within the window) has only finitely many distinct inputs, at most Σ_{k≤C} |𝒱|^k. Each gives EOS a positive probability, so there is ε > 0 with q(EOS|·) ≥ ε. Then A_m ≤ (1−ε)^m → 0 and the expected length is at most 1/ε. Du et al. Theorem 5.9 (PDF p. 9) proves that any fixed-depth transformer is tight, using boundedness of its outputs (compactness), which also covers unbounded context with bounded embeddings. ε can be astronomically small, so tightness says nothing about practical lengths; implementations impose a length cap, which makes the space finite.

**Hand example (ours, checked by script).** One letter a plus EOS.
- q(EOS at draw n) = 1/(n+1)²: A_m = ∏_{k=2}^{m+1}(1 − 1/k²) = (m+2)/(2m+2) → **1/2**. The finite strings carry total probability 1/2 although EOS is always possible.
- q(EOS at draw n) = 1/(n+1): A_m = ∏ n/(n+1) = 1/(m+1) → 0. Tight although the EOS probability tends to 0; P(length m) = 1/((m+1)(m+2)), which telescopes to 1.

So positive EOS probability is neither sufficient nor (Du p. 2) necessary.

**Paper examples.** Du Example 2.2 (PDF p. 3, figure): a bigram model whose state b never stops has total mass 0.1/(1−0.7) = 1/3. Example 2.4: a ReLU RNN with q(EOS) = 1/(e^t+1) is not tight, total mass ≈ 0.702 (their count starts at t = 0, where q = 1/2; starting at t = 1 gives 0.404). Corollary 5.4: maximum-likelihood n-gram estimates are tight.

**Decoding breaks it again.** Even a tight model can give an endless output under greedy, beam, top-k or nucleus decoding, since these may never consider EOS (Welleck Theorem 3.4, PDF p. 4, proof by constructing a tanh RNN). Ancestral sampling keeps the model's own distribution (same page).

---

## 3. Causal masking (main result)

### 3.1 The leak

To predict x_{n+1} from row n, feed x_{1:N} and compare each row with the next token. With unmasked attention row n reads x_{n+1}, its own label, and copying drives the loss down without any prediction. At generation time that token does not exist. [BERT](https://arxiv.org/pdf/1810.04805) (PDF p. 4) states the same problem for bidirectional conditioning: it "would allow each word to indirectly 'see itself' ".

Feeding each prefix separately would be honest and needs N forward passes.

### 3.2 The masked softmax

A_n = {m ≤ n}. a_{nm} = exp(s_nm + M_nm) / Σ_k exp(s_nk + M_nk), with M = 0 on allowed pairs and −∞ otherwise. This is exactly a softmax over A_n. Derivative ∂a_{nm}/∂s_{nk} = a_nm(δ_mk − a_nk) is 0 when k is masked: no output, no gradient.

Keep from old `masks`: scores 2, 1 and a future third score.

| Attempt | future score 0 | future score 5 |
| --- | --- | --- |
| score set to 0 | 0.665, 0.245, 0.090 | 0.665, 0.245, 0.090 |
| weight zeroed after softmax | 0.665, 0.245, 0 | 0.047, 0.017, 0 |
| score set to −∞ | 0.731, 0.269, 0 | 0.731, 0.269, 0 |

Zeroing the score leaves weight on the future (and in real attention its value). Zeroing the weight afterwards leaves the future score in the denominator, so visible weights total 0.91 or 0.06: an information leak through scale. Renormalising repairs it and equals the −∞ rule.

The triangle keeps N(N+1)/2 pairs: 524,800 of 1,048,576 at N = 1024. Padding mask shape [B,1,1,N], causal [N,N], combined [B,1,N,N]. PyTorch: in `scaled_dot_product_attention` a boolean True means *attend*; in `MultiheadAttention` True means *ignore* ([SDPA docs](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html), [MHA docs](https://docs.pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html); not reopened for this pack, but `checks/masks.py` asserts the behaviour). Left padding under a causal mask leaves an empty row: plain softmax gives NaN.

### 3.3 Main result

Call a map H ↦ F(H) on N×d arrays **causal** if for every n, rows 1..n of F(H) depend only on rows 1..n of H.

**Theorem 4 (causality through the layers; ours write-up of a standard induction).** The network x_{1:N} ↦ (z_1..z_N) with token and position embeddings, any number of blocks of masked multi-head attention and per-token layers, and a per-token output map, is causal.

**Proof.** Six facts.
1. *Embedding.* Row n is E[x_n] + P[n]: depends on x_n and the index n only.
2. *Rowwise map.* F(H)_n = f(H_n) is causal. This covers linear projections, the MLP, activation, LayerNorm and RMSNorm over the d features of one token (mean and variance come from that row alone), and the output matrix.
3. *Masked head.* q_n = H_n W_Q, k_m = H_m W_K, v_m = H_m W_V. The output is y_n = Σ_{m≤n} a_nm v_m, a_nm = exp(q_n·k_m/√d_h) / Σ_{j≤n} exp(q_n·k_j/√d_h). Every q, k, v that appears, **including those in the denominator**, comes from a row ≤ n.
4. *Heads.* Concatenation and the output projection are rowwise.
5. *Composition.* If F and G are causal then rows 1..n of G(F(H)) depend on rows 1..n of F(H), which depend on rows 1..n of H.
6. *Residual.* H ↦ H + F(H) is causal if F is.

A pre-norm block is H' = H + Attn(LN(H)), H'' = H' + MLP(LN(H')), built by 2-6. Induction on the number of blocks finishes. ∎

In derivative form: ∂z_n/∂h⁰_m = 0 for every m > n.

**Corollary (one pass = all prefixes).** Row n of the pass on x_{1:N} equals row n of a pass on x_{1:n} alone. Also the reason a KV cache is exact (link `kv-cache`), up to floating-point differences.

**Where the hypothesis fails:** batch norm in training mode (statistics pooled over all tokens), any norm or pooling across the token axis, a symmetric convolution, an unmasked layer anywhere in the stack (one is enough). Stacking does not leak: k masked layers still read only the past. Dropout noise drawn independently of the tokens does not break causality for a fixed draw.

**Theorem 5 (main result: assembling Theorems 1, 2, 4).** If the network is causal, then for every θ, p_θ(x_{n+1} | x_{1:n}) = softmax(z_n)_{x_{n+1}} multiply to a normalised distribution on 𝒱^N given x_1; one forward pass on x_{1:N} and targets x_{2:N+1} gives the exact log-likelihood; and its expectation is −(H(p) + KL(p‖p_θ)).

**Test to include:** change token m and check rows < m are unchanged. Assumes dropout off.

---

## 4. Training on shifted sequences

Inputs x_{1:N}, targets x_{2:N+1}, ids [B,N+1].

    ids                                  # [B,N+1]
    x, y = ids[:, :-1], ids[:, 1:]       # [B,N] each
    h = E[x] + position[:N]              # [B,N,d]
    h = causal_blocks(h)                 # [B,N,d]
    scores = norm(h) @ transpose(E)      # [B,N,|V|]
    loss = mean(cross_entropy(scores, y))

Loss L = −(1/N) Σ_n log p_θ(x_{n+1}|x_{1:n}), averaged over the batch, padding excluded. N graded predictions per sequence from N+1 tokens. Gradient of one term with respect to z_n: p_n − onehot(x_{n+1}).

**Teacher forcing.** Training conditions on the true prefix, not on the model's own earlier outputs (Murphy sec. 15.2.4, book PDF p. 539; named for recurrent networks, where it also allows the pass to be computed). Under maximum likelihood it is not a trick: Theorem 2 shows it is the likelihood itself. Original paper (Williams and Zipser 1989) not opened.

**Perplexity** = exp(L), per token (Bengio 2003, PDF p. 5: geometric average of 1/P). A uniform guess over k choices has perplexity k. Depends on tokenisation, so compare only with the same tokens or convert to bits per byte (GPT-2 PDF p. 4 reports per canonical unit). Untrained model: L ≈ log 50,257 = 10.82. A loss far below this on the first batch indicates a leak or a missing shift.

Old three-number example (keep; `checks/gpt.py`): probabilities 0.5, 0.25, 0.8: losses 0.693, 1.386, 0.223, total 2.303 = −log 0.1, mean 0.768, perplexity 2.15.

### Worked example by hand (ours, checked by script below)

Vocabulary {a, b}. Embeddings e_a = (1,0), e_b = (0,1). One attention head with W_Q = W_K = W_V = I, scores s_nm = (ln 3)·x_n·x_m, no positions, no residual. So a key equal to the query token has raw weight 3, a different one weight 1. Output row h_n; scores z = (ln 4)·h_n, hence p(a) = 1/(1 + 4^{−(h_a − h_b)}). x_1 is uniform: P(x_1) = 1/2 (given separately, so no BOS enters the attention).

| prefix | h (last row) | p(a next) |
| --- | --- | --- |
| a | (1, 0) | 4/5 |
| b | (0, 1) | 1/5 |
| aa | (1, 0) | 4/5 |
| ab | (1/4, 3/4) | 1/3 |
| ba | (3/4, 1/4) | 2/3 |
| bb | (0, 1) | 1/5 |

Check ab: query b, weights on (a, b) are 1 and 3, so h = (1/4, 3/4), h_a − h_b = −1/2, p(a) = 1/(1 + 4^{1/2}) = 1/3.

Joint probabilities of all 8 texts of length 3:

| x | aaa | aab | aba | abb | baa | bab | bba | bbb |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | 8/25 | 2/25 | 1/30 | 1/15 | 1/15 | 1/30 | 2/25 | 8/25 |

Sum = 2·(8/25 + 2/25 + 1/30 + 1/15) = 2·(1/2) = 1.

Loss on "aba": targets b (probability 1/5) and a (1/3). Total log 15 = 2.708, mean 1.354, perplexity √15 = 3.87, worse than the uniform 2, because this model expects repeats. Including x_1: −log(1/30)/3 = 1.134, perplexity 30^{1/3} = 3.11.

**The same numbers without the mask.** Row n now reads all three tokens. For "aba" the rows are (6/7,1/7), (2/5,3/5), (6/7,1/7). Row 1, which predicts x_2, is (1,0) for "aaa" but (3/5,2/5) for "abb": it reads its own answer. Multiplying the two "next-token" outputs as if they were conditionals and summing over all 8 texts gives **1.269**, not 1 (aab: 0.099, aba: 0.058, abb: 0.157). The product is no longer a probability. This is the cleanest demonstration of why Theorem 1 needs causality; use it.

Script (run with `python3 -I` from an empty directory; reproduces the tables, 1.269 and both termination limits):

```python
from math import log, prod
from itertools import product
E = {"a": (1, 0), "b": (0, 1)}
def row(seq, t, causal=True):
    keys = seq[:t+1] if causal else seq
    w = [3 if k == seq[t] else 1 for k in keys]
    return [sum(wi for wi, k in zip(w, keys) if E[k][c]) / sum(w) for c in (0, 1)]
def pa(h): return 1 / (1 + 4 ** -(h[0] - h[1]))
def joint(x, causal):
    out = 0.5
    for t in range(2):
        q = pa(row(x[:2] if causal else x, t, causal))
        out *= q if x[t+1] == "a" else 1 - q
    return out
for causal in (True, False):
    print(sum(joint("".join(x), causal) for x in product("ab", repeat=3)))  # 1.0, 1.2686
print(-log(joint("aba", True) / 0.5))                                         # 2.708 = log 15
print(prod(1 - 1/(n+1)**2 for n in range(1, 10**6)), prod(1 - 1/(n+1) for n in range(1, 10**6)))  # 0.5, 1e-6
```

---

## 5. The GPT architecture

GPT-1 ([eq. 1-2](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf), PDF p. 3): h_0 = U W_e + W_p; h_l = transformer_block(h_{l−1}); P(u) = softmax(h_n W_e^T). Token table is reused as output matrix ("tied"; link `embeddings`). The objective is a windowed log-likelihood Σ log P(u_i | u_{i−k}..u_{i−1}), so the trained model is an autoregressive model of finite order k (ours).

**GPT-1 sizes** (PDF p. 5): 12 blocks, width 768, 12 heads, MLP 3072, GELU, learned positions, BPE with 40,000 merges, context 512, BooksCorpus (over 7,000 books), 100 epochs, batch 64, perplexity 18.4 per token.

**GPT-2 changes** (PDF p. 4): LayerNorm moved to the input of each sub-block and one added after the last block; residual-layer initialisation scaled by 1/√N_layers; vocabulary 50,257; context 1024. Four sizes: 12/768, 24/1024, 36/1280, 48/1600.

**Parameter count (ours, with biases, pre-LN block, MLP 4d).** Per block: attention 4d² + 4d, MLP 8d² + 5d, two LayerNorms 4d: total 12d² + 13d. Plus table |𝒱|d, positions Cd, final norm 2d, output tied.

| | blocks | token table | positions | norm | total | paper prints |
| --- | --- | --- | --- | --- | --- | --- |
| 12 × 768 | 85,054,464 | 38,597,376 | 786,432 | 1,536 | 124,439,808 | 117M |
| 48 × 1600 | 1,475,558,400 | 80,411,200 | 1,638,400 | 3,200 | 1,557,611,200 | 1542M |

The [repository README](https://github.com/openai/gpt-2) says "our original parameter counts were wrong"; the model card lists 124M, 355M, 774M, 1.5B.

**GPT-3** (PDF p. 8, Table 2.1): 96 layers, width 12,288, 96 heads of 128, 175.0B parameters, context 2048, trained on 300B tokens; eight sizes from 125M. Same model as GPT-2 except alternating dense and locally banded sparse attention. Data (PDF p. 9, Table 2.2): filtered Common Crawl 410B tokens (60% of the mix), WebText2 19B (22%), Books1 12B (8%), Books2 55B (8%), Wikipedia 3B (3%).

A misconception to drop: the model holds no finished answer. Each step outputs one distribution over tokens; what persists between steps is the text and quantities computed from it.

Cost: training one sequence is one pass with N(N+1)/2 allowed score pairs per head and layer (a dense kernel computes N²).

---

## 6. Masked language modelling (BERT)

**Idea** ([PDF p. 4](https://arxiv.org/pdf/1810.04805)). Keep both sides and hide the answer instead: choose 15% of positions; of those, 80% become [MASK], 10% a random token, 10% unchanged. Predict the original token at chosen positions only. Loss L = −(1/|M|) Σ_{n∈M} log p(x_n | x̃). Unlike a denoising autoencoder, unchosen tokens are not reconstructed. Every factor conditions on the same corrupted x̃, so the factors are not a chain rule and do not multiply to p(x).

Stated reasons (PDF pp. 4, 12): [MASK] never appears at fine-tuning time; keeping some words forces a representation of every input token; random replacement is only 1.5% of all tokens. Convergence is slightly slower than left-to-right (PDF pp. 12-13).

Counts for 512 tokens: not chosen 435.2; [MASK] 61.4; random 7.7; unchanged 7.7; about 77 graded. Two-position loss: probabilities 0.6, 0.25 give 0.511, 1.386, mean 0.949; dividing by 5 tokens wrongly gives 0.379.

Inputs: token + segment + position embeddings; [CLS] first, [SEP] between sentences (PDF p. 5, Fig. 2). Also trained on next-sentence prediction (50% true next); total loss is the sum (PDF p. 13). BERT-Base 12 layers, 768, 12 heads, 110M; Large 24, 1024, 16, 340M (PDF p. 3). Vocabulary 30,000 WordPieces. Trained 1,000,000 steps of 256 × 512 tokens, about 40 epochs over 3.3B words (PDF p. 13). Estimate: 12·12·768² = 84.9M plus table 23.0M.

**Ablation (Table 8, PDF p. 16), mask/same/random, MNLI fine-tune; NER fine-tune; NER features (dev):** 80/10/10: 84.2, 95.4, 94.9. 100/0/0: 84.3, 94.9, 94.0. 80/0/20: 84.1, 95.2, 94.6. 80/20/0: 84.4, 95.2, 94.7. 0/20/80: 83.7, 94.8, 94.6. 0/0/100: 83.6, 94.9, 94.6. Authors: fine-tuning is "surprisingly robust"; the all-[MASK] choice hurts mainly the feature-based use. **This weakens the old chapter's claim** that without unchanged tokens the model has "no reason to build a good row". Say: a plausible motive, with a small measured effect.

**What each model can compute** (ours, standard):

| | causal LM | masked LM |
| --- | --- | --- |
| p(x) for a whole string | exact, one pass | not defined by the objective |
| sample from its own p | exact, token by token | no ancestral order; needs MCMC |
| token given left context | direct | trained on complete inputs, prefixes are unfamiliar |
| token given both sides | p(x_n = v \| rest) ∝ p(x_{<n}, v, x_{>n}): exact but |𝒱| sequence evaluations | direct, one pass |
| graded positions per pass | all | about 15% |

**Do BERT's conditionals come from one joint?** Not necessarily. Two-token example ([Goyal, Dyer, Berg-Kirkpatrick](https://arxiv.org/pdf/2106.02736), PDF p. 3; proof ours): p(X1|X2) puts 0.99 on X1 = X2, while p(X2|X1) is (0.5, 0.5) for both values of X1. The second says X1 and X2 are independent, so p(X1|X2) could not depend on X2; the first says it does. No joint has both. A causal model cannot have this problem: its |𝒱|^L − 1 free numbers are exactly those of a joint ([Young, Chen, You](https://arxiv.org/pdf/2301.00068), PDF pp. 1-2), while a masked model offers many more conditionals than a joint has freedom. They report that UL2-20B's two masking patterns disagree on 14% of MMLU questions on average (PDF p. 2), and study BERT-base upwards.

**Credit and retraction.** [Wang and Cho 2019](https://arxiv.org/pdf/1902.04094) proposed reading BERT as a Markov random field and sampling by Gibbs. [Cho's erratum, May 2019](https://kyunghyuncho.me/bert-has-a-mouth-and-must-speak-but-it-is-not-an-mrf/): the derivation was wrong ("It is a generative model and must speak, but it is not an MRF"), and there may be no joint from which the conditionals derive. Goyal et al. (2022, ICLR) define an energy from the logits and sample by Metropolis-Hastings with BERT as proposal.

**When to use which** (from the sources, no thresholds exist): masked encoders for classification, tagging and span extraction where the whole text is available; causal models for generation and likelihood. GPT-3 authors say leaving out bidirectionality may cost them on fill-in-the-blank and comparison tasks (PDF p. 33). Variants not opened beyond abstracts: XLNet permutation objective ([1906.08237](https://arxiv.org/pdf/1906.08237)), T5 span infilling.

---

## 7. Generation as ancestral sampling

Draw x_{n+1} ~ p_θ(·|x_{1:n}), append, stop at EOS or a cap. **Exactness (ours):** the probability of producing a string is the product of the probabilities of its draws, which is p_θ(x) by definition; no approximation, given temperature 1, no truncation and arithmetic errors aside. Beyond the context window C, only the last C tokens are read, so long generation is an order-C Markov chain. Each new token costs one pass; the cache is `kv-cache`'s subject. How to reshape the distribution is `decoding`'s subject.

**Errors feed back.** At training time prefixes come from p; at generation they come from p_θ. Theorem 2 weighs conditionals only on p's prefixes, so once the model has produced a prefix that data rarely shows, nothing has constrained the next conditional. Bengio, Vinyals, Jaitly and Shazeer ([scheduled sampling](https://arxiv.org/pdf/1506.03099), PDF pp. 1-3) argue mistakes "can be quickly amplified" and feed the model its own samples during training; on MSCOCO BLEU-4 rises 28.8 → 30.6, and always using model samples gives 11.2 (their Table 1, PDF p. 6). The name "exposure bias" is commonly credited to Ranzato et al. 2016 ([1511.06732](https://arxiv.org/pdf/1511.06732)), per He et al.'s account.

**The dispute.**
- Maximum likelihood is consistent: with enough data and capacity p_θ = p, and then generated prefixes have the data's distribution (Theorem 2).
- [Huszár 2015](https://arxiv.org/pdf/1511.05101) (PDF pp. 3-5): scheduled sampling is **not** consistent. For length 2, when the first token is always replaced by a model sample, the second prediction receives a x_1' unrelated to the true x_2, so the best output is the marginal p(x_2): the optimum is p(x_1)p(x_2), not p(x_1, x_2). (Proof ours in words, his eq. 6-8 formally.)
- [He, Zhang, Zhou, Glass](https://arxiv.org/pdf/1905.10617) (PDF pp. 1-2, 6-8) feed true prefixes instead of generated ones and measure the gain: about 1-2% on automatic metrics (ratios ≤ 1.01 BLEU-type, ≤ 1.02 distributional), with no growth with prefix length up to 100, and a "self-recovery" ability; shuffled prefixes give 5-11% on BLEU. Their setting: open-ended generation with LSTM and Transformer-XL models on Wikipedia text.
- [Schmidt 2019](https://arxiv.org/pdf/1910.00292) (PDF p. 1): the problem is better seen as generalisation; bias has not been separated from ordinary test log-likelihood.

Safe wording: the train/generation mismatch is real when the model is wrong; how much it costs is disputed, and the measured incremental effect in one careful study was small.

---

## 8. The most probable sequence (keep short; `decoding` owns search)

The mode argmax_x p_θ(x) is a different object from a sample. Hand example (ours): N independent tokens with p(a) = 0.6. The mode is all a, probability 0.6^N, yet a typical sample has about 60% a. For N = 100 the mode has probability about 7×10^−23. In the worked model the best first choice need not start the best string in general (old decoding tree: 0.6 × 0.5 = 0.30 against 0.4 × 0.9 = 0.36; `decoding` owns it).

**Evidence, translation** ([Stahlberg and Byrne, EMNLP 2019](https://arxiv.org/pdf/1908.10090), `catemptytongue`, Table 1, PDF p. 3; Transformer-Base, WMT15 English-German, 2,169 sentences). Exact search is possible because log-probabilities only decrease as a string grows.

| search | BLEU | length ratio | search errors | empty |
| --- | --- | --- | --- | --- |
| greedy | 29.3 | 1.02 | 73.6% | 0.0% |
| beam 10 | 30.3 | 1.00 | 57.7% | 0.0% |
| exact | 2.1 | 0.06 | 0.0% | 51.8% |

Other models (Table 2, PDF p. 4): LSTM 47.7% empty, SliceNet 41.2%, Transformer-Big 25.8%. Beam 100 still has 53.62% search errors. Forbidding translations shorter than a quarter of the source length does not remove the bias to short outputs. Their conclusion: vanilla NMT "requires just the right amount of beam search errors". The claim is about these translation models only.

**Evidence, open-ended text** ([Holtzman et al., ICLR 2020](https://arxiv.org/pdf/1904.09751), `nucleus`): human continuations have much lower and more variable per-token probability than beam output (Fig. 2, PDF p. 2). Table (PDF p. 7): perplexity of human text 12.38, beam b=16 1.48; repetition 0.28% against 28.94%. At b ≥ 64 GPT-2 Large and XL prefer to stop at once (Fig. 1 caption, PDF p. 1). Maximisation and pure sampling both failed in their study, the latter through an "unreliable tail". Link `decoding`, `decoder-sampling`.

---

## 9. Prompting and in-context learning

A task with input u and output y is the conditional p(y | u, description). The same network that models text can be asked for it: write u into the prefix and sample the continuation. No parameter changes. This follows from the chain rule; that the conditional is *good* is empirical.

**GPT-2** (PDF pp. 2-7): condition on text that implies the task; "TL;DR:" for summaries, "english = french" pairs for translation. 1.5B model: CoQA 55 F1 (baselines trained on 127,000+ question-answer pairs, matches or beats 3 of 4); translation WMT-14 English-French 5 BLEU, French-English 11.5 (SOTA unsupervised 33.5); Natural Questions 4.1% exact match; LAMBADA accuracy 19% → 52.66%; "TL;DR:" adds 6.4 points over no hint on an aggregate summarisation metric. Much remains rudimentary (PDF p. 9).

**GPT-3 definitions** (PDF pp. 5-7): zero-shot = instruction only; one-shot = one demonstration; few-shot = as many as fit, typically 10-100. No gradient updates. "In-context learning" is their name; they avoid claiming the task is learned from scratch (PDF p. 4 footnote, p. 34).

| task | zero | one | few | source (PDF p.) |
| --- | --- | --- | --- | --- |
| TriviaQA, accuracy | 64.3 | 68.0 | 71.2 | 5, 13 |
| CoQA, F1 | 81.5 | 84.0 | 85.0 | 5 |
| Natural Questions | 14.6 | 23.0 | 29.9 | 14 (fine-tuned T5: 36.6) |
| LAMBADA, accuracy | 76.2 | 72.5 | 86.4 | 12 |

One-shot below zero-shot on LAMBADA: the one- and few-shot prompts use a different fill-in-the-blank format, and one example is too few to show the pattern. PTB perplexity 20.5 zero-shot against previous 35.8 (PDF p. 11). Weak spots: WIC, ANLI near chance; RACE, QuAC (PDF p. 33).

**What demonstrations do** ([Min et al. 2022](https://arxiv.org/pdf/2202.12837), PDF p. 1): replacing labels by random ones "barely hurts" on classification and multiple-choice tasks, over 12 models including GPT-3; format, label set and input distribution matter. This is for those task types and models; do not say examples' labels never matter. GPT-3 itself leaves open whether few-shot learning learns or recognises (PDF p. 34).

---

## 10. Limits, open questions

**Contamination.** Web pretraining may contain test sets. GPT-2 8-gram overlap of benchmark test sets with WebText training 1-6%, average 3.2%, and their own splits overlap 5.9% on average (PDF p. 8, Table 6); removing LAMBADA overlaps moved 63.2% → 62.9%. GPT-3: a filtering bug left some overlaps (PDF p. 9); effect small on most, LAMBADA had substantial genuine contamination with under 0.5% score change (PDF p. 33). Link `contamination`.

**Likelihood is not usefulness.** Likelihood, sample quality and task performance can diverge in high dimension ([Theis, van den Oord, Bethge](https://arxiv.org/pdf/1511.01844), PDF pp. 1-2; their examples are images). [InstructGPT](https://arxiv.org/pdf/2203.02155) (PDF p. 2): labellers prefer outputs of a 1.3B model trained with human feedback to those of the 175B GPT-3. The objective also weights every token equally (GPT-3 PDF p. 34).

**Order of factorisation.** The chain rule holds in any order, so the joint is the same in principle. A trained model is not indifferent: [Vinyals, Bengio, Kudlur](https://arxiv.org/pdf/1511.06391) show order changes results (abstract). [Berglund et al., ICLR 2024](https://arxiv.org/pdf/2309.12288) (PDF pp. 1-2): finetuned on "A is B", GPT-3 and Llama-1 do not then produce A from a question about B; GPT-4 answers 79% of celebrity-parent questions and 33% of the reverse. The deduction succeeds when the fact is in the context.

**Other limits.** A fixed window. A probability over tokens, so depends on the tokeniser. Repetition and incoherence over long passages (GPT-3 PDF p. 33). No grounding (p. 34). Poor sample efficiency (p. 34).

**Open.** When in-context learning is new learning and when recognition; how much exposure bias matters for long generations and agents; whether other orders or bidirectional objectives at scale do better.

**Check yourself** (answers ours):
- Remove the mask, keep the shift: each row can read its label; loss near zero, poor generation, and the product stops summing to 1.
- Keep the mask, forget the shift: the model learns to copy.
- q(EOS) = 1/(n+1)^2 at draw n: what does ancestral sampling do? (Runs forever with probability 1/2.) For a model with a finite window, can this happen? (No.)
- **Use of the main result in a new setting:** generate right to left (mask the other triangle, shift the other way). Is the product still a distribution? Yes, Theorem 1 holds in any order. And with a mask that lets row n read n and n+2 but not n+1? No: row n reads a later target.
- A network reads tokens in "blocks of 4": rows may see to the end of their own block. Which factors are illegitimate? (Every row except the last in its block reads its target.)
- Compute p(x_2 = a | x_1 = b, x_3 = a) in the worked model using only causal outputs: ∝ p(a|b)·p(a|ba) = (1/5)(2/3) = 2/15; for x_2 = b: (4/5)(1/5) = 4/25. Result 5/11 for a, 6/11 for b (ours).
- Perplexity falls from 20 to 10: average loss falls by log 2.

---

## From the old chapters

- Ids in `gpt.mdx`: `chain`, `shift`, `score`, `write`, `size`. Keep all (titles may change). `book/exercises/gpt.yaml` (`gpt`, about line 1205): prediction prompt after `score` ("one word in a thousand probability zero": answer, loss infinite); recall items point at `shift` and `size` (first loss against log |𝒱|). So the loss material stays at `score` and the parameter counts or checks at `size`.
- Keep the inline SVG in `shift` (inputs "the ferry left the", targets "ferry left the pier"), the 0.5/0.25/0.8 example, the counts, both code tests (late-token change, first-batch loss), the BERT comparison "154 of 1023" (15% of 1024).
- `checks/gpt.py` asserts 0.693, 1.386, 0.223, 2.303, 0.768, 2.15, 10.8, 85.1/38.6/124.4M, 154, 20.1, 10.0. Extend it with the worked example above.
- `masks` ids `leak`, `zero`, `triangle`, `opposite`, `hold`; `bert` ids `blank`, `corrupt`, `loss`, `use`. Both are still separate pages with their own `book/exercises/gpt.yaml` entries and checks (`checks/masks.py`, `checks/bert.py`); leave them unless the coordinator redirects the pages. Take `masks` core (the table above, triangle, padding) into section 3.
- Fix or drop from old text: "A model that is good at one small question ... is a model of complete texts" needs the EOS condition; "GPT uses almost the same design" is fine for GPT-3.
- `book/sources.json` has `gpt1`, `gpt2`, `gpt3`, `gpt2code`, `bert`, `nucleus`, `gnmt`, `transformer`, `instructgpt`. New: shannon48, bengio03, tight (Du et al. 2023), welleck-consist, sched, huszar-ss, he-exposure, schmidt-exposure, catemptytongue, wang-cho, cho-erratum, goyal-mlmebm, mlm-incons, rethink-demo, theis, reversal, ordermatters. Check for existing ids first.

## Figures (`public/figures/gpt/`, cropped and viewed; licences unchecked: record in `book/reviews/gpt.md`)

1. `neural-lm.webp` (section 1): "A neural language model: each previous word is looked up in a shared table C, the vectors pass through a tanh layer, and a softmax gives the next word. Dashed arrows are optional direct connections. Bengio et al., [A neural probabilistic language model](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf), 2003, fig. 1." Their w_t ↔ our x_n, C ↔ E, n ↔ window length.
2. `termination.webp` (section 2 or appendix): "Two bigram models. Above, state b can never reach EOS, and the finite strings carry total probability 1/3. Below, b stops with probability 0.1 and the total is 1. Du et al., [A measure-theoretic characterization of tight language models](https://arxiv.org/pdf/2212.10502), 2023, fig. 1, panels stacked." Their p̄ ↔ our q.
3. `masked-vs-causal.webp` (section 6): "Which inputs each row reads. BERT: all of them in every layer. GPT: itself and those to the left. Devlin et al., [BERT](https://arxiv.org/pdf/1810.04805), fig. 3, ELMo panel omitted." E_n embeddings, T_n output rows.
4. `empty-translation.webp` (section 8): "Ratio of translation length to source length. Beam search roughly follows the references; the exact mode of the same model is nearly empty for over half the sentences. Beam-10 bar at 0.9-1.1 is clipped. Stahlberg and Byrne, [On NMT search errors and model errors](https://arxiv.org/pdf/1908.10090), 2019, fig. 3."
5. `beam-probability.webp` (section 8): "Probability the model gives each token, for beam-search text and for a human continuation of the same context. People often choose improbable tokens. Holtzman et al., [The curious case of neural text degeneration](https://arxiv.org/pdf/1904.09751), 2020, fig. 2."
6. `shot-settings.webp` (section 9; tall, show narrow): "Zero-, one- and few-shot prompts for one task. Only the text in the context changes. Brown et al., [Language models are few-shot learners](https://arxiv.org/pdf/2005.14165), 2020, fig. 2.1, fine-tuning column omitted."

Priority if fewer: 3, 4, 2, 6, 1, 5. At 390 px the BERT and Du crops have small labels but are readable when the image is full width.

## Not opened or not verified

Markov; Shannon 1951; Jelinek and Mercer 1980; Katz 1987; Bengio and Bengio 2000; Elman 1990; Mikolov 2010; Liu et al. 2018; Williams and Zipser 1989; Chi 1999; Meister et al. 2022; Bishop sec. 13.1; Murphy sec. 15.7 (pp. 567-574). PyTorch reference pages not reopened. Du et al.'s Theorem 5.9 proof (compactness) read only as stated in section 5.2. Welleck's proofs unread. XLNet, Ranzato, Vinyals "order matters": abstracts or downloads only. GPT-1's month (June 2018) comes from memory, the PDF is undated: write "2018". The dates of GPT-2 (February 2019) and GPT-3 (May 2020) likewise: write the year.
