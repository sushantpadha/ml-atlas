# Attention pack

Part A is applied to the chapter. Place part B by its headings, since line numbers have moved.

## B. New passages

**B1. Motivation for self-attention (10).** Old chapter: after embedding, the row for "it" is the same in every sentence; it must collect information from other rows before it can mean anything. Put it where self-attention starts (line 139), with the condition: before position information and context are added.

**B2. Does dilution happen? (5)** Put after line 99.
- Theory: [Hahn (2020), Lemma 5](https://arxiv.org/pdf/1906.06755#page=9): in a soft-attention transformer with fixed parameters, exchanging one input symbol changes the final activation by O(1/n). [Chiang and Cholak (2022)](https://arxiv.org/pdf/2202.12172#page=1): explicit constructions still recognise PARITY and FIRST perfectly, layer normalisation can drive cross-entropy to zero at any length, and multiplying logits by log n helps length generalisation.
- [Veličković et al. (2025), "Softmax is not enough"](https://arxiv.org/pdf/2410.01104#page=4): bounded logits give weights Θ(1/n) (Lemma 2.1); with a finite input vocabulary and continuous layers, every global head disperses (Theorem 2.2). Experiment (table 1, p. 7): a max-retrieval model trained on ≤16 items scores 98.6% at 16, 81.3% at 256, 53.8% at 1,024, 12.4% at 16,384; an adaptive temperature raises the last to 14.0%, so it barely rescues it.
- [Nakanishi (2025), Scalable-Softmax](https://arxiv.org/pdf/2501.19399#page=3): multiply logits by s log n, s learned. A gap above about 1/s then keeps the top weight as n grows (eqs. 8-9), the log N of the chapter's eq. (3). 162M-parameter models trained at length 1,024 keep needle retrieval to about 10 times that length (RoPE base raised 50x), where softmax fails (pp. 6-7). Preprint, one author.
- Bound to state: trained models with length-dependent temperature, or logit ranges that grow, escape the premise.

Figure: `figures/attention/dispersion.webp`. Alt: `Eleven heatmaps; a sharp dark column fades to uniform pale as the item count doubles.` Caption: `Each frame doubles the number of items, from 16. Rows are inputs, columns the 16 largest keys; the correct one is rightmost. Veličković et al., [Softmax is not Enough](https://arxiv.org/pdf/2410.01104#page=3), fig. 2, p. 3, CC BY 4.0.` (Labels are tiny at 390 px; the fading still reads.)

**B3. Limits and open questions (11).**
- Rank collapse. [Dong, Cordonnier, Loukas (2021), theorem 2.2](https://arxiv.org/pdf/2103.03404#page=4): single-head, L layers, no skips or MLPs, ‖W_QK^l‖_1 ‖W_V^l‖_{1,∞} ≤ β, γ depending on the attention entries: ‖res(SAN(X))‖_{1,∞} ≤ (4γβ/√d_qk)^{(3^L−1)/2} ‖res(X)‖^{3^L}_{1,∞}, res = distance from a matrix of identical rows. Guarantees convergence only when 4γβ < √d_qk and the input residual is small. Theorem 2.3 (p. 5) covers H heads. Skip connections stop it (Claim 3.1, p. 6).
- Attention sinks. [Xiao et al. (2024)](https://arxiv.org/pdf/2309.17453#page=2): trained language models put much weight on the first tokens whatever their content (fig. 2, p. 3: Llama-2-7B, 256 sentences of length 16; from layer 2 up). Keeping 4 initial tokens with a sliding window keeps streaming stable. Their explanation (pp. 2, 4) is that softmax must sum to one even when nothing matches. It is a hypothesis; position matters more than content (p. 4).
- Not Lipschitz. [Kim, Papamakarios, Mnih (2021), theorem 3.1](https://arxiv.org/pdf/2006.04710#page=3): dot-product multi-head self-attention with nonzero weights is not Lipschitz in any p-norm on unbounded inputs; it is on compact sets. L2-distance attention with tied W_Q = W_K is Lipschitz (theorem 3.2, p. 4).
- Score function. [Britz et al. (2017), table 5](https://arxiv.org/pdf/1703.03906#page=6), newstest2013 BLEU, 4 runs: multiplicative at width 128/256/512/1024: 22.03/22.33/21.78/18.22; additive 22.23/22.33/22.47/22.10; no attention 9.98 (state only), 11.57 (state fed each step). One GRU baseline. Authors: additive "slightly but consistently" better (tied at 256). Unscaled multiplicative failing at 1024 fits the scaling argument (our reading).
- Older content addressing. [Graves, Wayne, Danihelka (2014), eqs. 5-6](https://arxiv.org/pdf/1410.5401#page=8): weights = softmax(β·cosine(k, M_i)) over memory rows, β a learned "key strength". It predates the Transformer and is (3)'s sharpness knob.
- Open: whether learned projections realise alternative weights on real inputs; whether trained logit gaps grow like log N; why sinks form and whether to prevent them.
