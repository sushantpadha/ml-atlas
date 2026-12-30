# Source pack: `positions` (position information)

"Ours" marks a derivation or example made for this pack. None is claimed as new mathematics. Page numbers are PDF pages of the file linked. Sources were opened and read at the pages given, not in full. Numbers marked [script] come from `.sources/packs/positions-check.py` (`python3 .sources/packs/positions-check.py`, numpy only). **[appendix]** marks material a first reading can skip.

## 0. Assignment and corrections

- Tier **full**. `src/graph.ts`: title "Position information", question "Why does attention need a way to distinguish token order?", idea "Content-only self-attention is permutation equivariant, so position signals let the model use order and distance." Needs `embeddings`, `attention`.
- Covers the core of `rope`. The `rope` page keeps frequency scaling, two-dimensional forms and implementation.
- Neighbours: `kernel-approximation` owns Bochner's theorem, `long-context` usable context, `vit` grid interpolation, `kv-cache` cache mechanics, `block` the block and its equivariance proof.

**Essence** (entry, tightened). Self-attention without a mask commutes with permutations of its tokens, so order must be supplied. If a score q^⊤ P_m^⊤ S_n k may depend on the positions only through n − m, then queries and keys are acted on by powers of one invertible matrix (the queries by its inverse transpose). If the maps preserve length the two actions coincide and are rotations and sign flips: RoPE.

**Question.** What can attention not distinguish, and which ways of adding position give scores that depend on relative distance?

**Corrections to the entry.**

1. **The group argument is published.** Do not call it ours. STRING (Schenck et al. 2025, [Theorem 3.2 and 3.4](https://arxiv.org/pdf/2502.02562), pp. 4-5 and 19) proves: if R(r_i)^⊤R(r_j) = R(r_j − r_i), R(0) = I and R is continuously differentiable, then R is the exponential of commuting skew-symmetric generators, and equals P RoPE P^⊤ for an orthogonal P. See the history in 1. What we did not find in any source is the version in 7 that starts from two *unrelated* maps P_m, S_n on integers and derives that they are powers of one matrix. It is a small extension of the published argument; present it as "the standard group argument" with that credit.
2. **The main result does not need length preservation to separate queries and keys cleanly, but it does to give P = S.** In general S_n = A^n and P_m = (A^{-⊤})^m. The entry's "P_m^⊤ = G(−m)" is right; queries and keys use the same matrix only if A is orthogonal.
3. **"One layer still ignores the order of earlier tokens, but prefix size leaks."** True only relative to distinct tokens. A softmax average does not change when every token in the prefix is duplicated, so a sequence of copies of one token gives the same output at every position, at any depth [script §2]. With a beginning-of-sequence token that occurs once, one head outputs exactly 1/n (Kazemnejad et al., Theorem 1).
4. **Cross terms are not the only thing that breaks the sinusoidal property.** Even the position-position term p_m^⊤ W_Q^⊤W_K p_n depends on m and n separately for general weights [script §5].
5. **"Decay."** A score of rotations cannot even decay to zero: it returns arbitrarily close to any earlier value (7.5). RoFormer bounds a sum; it says nothing about each score.
6. **Murphy** says attention is "permutation invariant" ([book](https://probml.github.io/pml-book/book1.html), PDF p. 558, sec. 15.5.3). The layer is equivariant.
7. **ALiBi** extrapolates in perplexity and mostly fails on Kazemnejad et al.'s tasks. Keep the two apart. Also: RoPE in a 1B model blows up in perplexity past its training length, yet in ALiBi's smaller experiment it gains for a few hundred tokens first.
8. **T5 and xPos** are now opened. T5's bias is a learned scalar per head and offset bucket. xPos is exactly the main result with a non-orthogonal A.

**Core statement** (suggested, ours):
> **Relative position.** A dot-product score depends on positions only through their offset, for all queries and keys, exactly when keys are multiplied by A^n and queries by (A^{-⊤})^m for one invertible A. Lengths are preserved when A is orthogonal, and then this is a set of plane rotations: rotary position embedding.

## 1. Introduction and history

**Starting point.** The student knows q = W_Q x, scores q_m^⊤k_n/√d_h and a softmax over keys (`attention`). A recurrent network computes h_n from h_{n−1} and x_n, and a convolution uses weights indexed by offset, so both have order built in. Attention replaces both by a sum over tokens, and a sum does not depend on the order of its terms.

**The two sentences.** "Dog bites man" and "Man bites dog" hold the same tokens. With dog=(1,0), bites=(1,1), man=(0,1) and q=k=v=x (no √d), the output row for "dog" is (0.845, 0.578) in both [script §1].

**Dated history.**

- **2017.** Vaswani et al. add sinusoidal vectors to the embeddings, and report that learned ones (as in Gehring et al. 2017, not opened) did nearly as well ([sec. 3.5, p. 6](https://arxiv.org/pdf/1706.03762)): dev BLEU 25.7 learned against 25.8 sinusoidal (Table 3 row E, p. 9). They chose sinusoids because P_{pos+k} is a linear function of P_pos and might extrapolate.
- **2018.** Shaw, Uszkoreit and Vaswani put learned vectors for the offset inside attention ([paper](https://arxiv.org/pdf/1803.02155), pp. 2-3).
- **2019.** T5 (Raffel et al.) keeps only a learned scalar bias per offset ([paper](https://arxiv.org/pdf/1910.10683), p. 5).
- **2021.** Su et al. propose rotary position embedding, RoPE ([RoFormer](https://arxiv.org/pdf/2104.09864); journal version Neurocomputing 568:127063, 2024). They ask for ⟨f_q(x_m, m), f_k(x_n, n)⟩ = g(x_m, x_n, m − n) (eq. 11, p. 4) and solve it in two dimensions with complex numbers (sec. 3.4.1, pp. 6-7), then stack blocks (sec. 3.2.2, p. 5). Su's earlier blog post was not opened (the site refused the fetch).
- **2021.** Press, Smith and Lewis propose ALiBi, a fixed linear bias ([paper](https://arxiv.org/pdf/2108.12409), ICLR 2022).
- **2022.** Haviv et al.: causal language models learn positions without any encoding ([paper](https://arxiv.org/pdf/2203.16634)). Sun et al.: xPos adds a decay to RoPE ([paper](https://arxiv.org/pdf/2212.10554)).
- **2023.** LLaMA uses RoPE ([p. 3](https://arxiv.org/pdf/2302.13971)). Chen et al. extend trained RoPE models by rescaling positions ([Position Interpolation](https://arxiv.org/pdf/2306.15595)), then YaRN ([paper](https://arxiv.org/pdf/2309.00071)). Kazemnejad et al. compare encodings on length generalisation tasks ([paper](https://arxiv.org/pdf/2305.19466)).
- **Theory after the fact.** Kogkalidis, Bernardy and Garg (2023) *postulate* that relative offsets act through powers W^p of one orthogonal matrix and show this equals RoPE with a learned basis ([Algebraic Positional Encodings](https://arxiv.org/pdf/2312.16045), secs. 3.1-3.2, pp. 3-5). STRING (2025) proves the converse direction for one shared map: the offset property forces commuting skew generators (Theorem 3.2) and RoPE in a rotated basis (Theorem 3.4). ComRoPE ([Yu et al. 2025](https://arxiv.org/pdf/2506.03737), Theorem 1, p. 4) and [Rethinking RoPE](https://arxiv.org/pdf/2504.06308) (Theorem 1, pp. 3-4) prove that among R = exp(Σ x_i B_i) the property holds iff the B_i are skew and commute (both *assume* the exponential form). [GRAPE](https://arxiv.org/pdf/2512.07805) (ICLR 2026, pp. 3-4) starts from the one-parameter group exp(nL) and recovers ALiBi through non-orthogonal (unipotent) actions.

**Questions the chapter answers:** what is attention blind to; does a causal mask cure it; why adding position vectors mixes position with content; which scores depend only on the offset; why rotations; what the frequencies control; whether a model works on longer inputs.

## 2. Permutation equivariance

**Definition.** F : R^{N×d} → R^{N×d} is permutation equivariant if F(ΠX) = Π F(X) for every N×N permutation matrix Π. *Invariant* means F(ΠX) = F(X). The layer is the former; a sum or mean over its rows is the latter.

**Proposition** (standard; block pack section 2; Yun et al. [Claim 1](https://arxiv.org/pdf/1912.10077), p. 3, in columns-first form). Without positions or a mask, every part of a transformer block is equivariant, so any stack is. *Proof.* A row-wise f (MLP, layer norm) applied to ΠX gives row π(i) of f(X) as row i. For attention, Q, K, V of ΠX are ΠQ, ΠK, ΠV, the score matrix is Π QK^⊤ Π^⊤, a row softmax commutes with permuting rows and columns, so A(ΠX) = Π A Π^⊤ and the output is Π A Π^⊤ Π V = Π A V. Sums and compositions of equivariant maps are equivariant. ∎

Consequence: any prediction read from one token (a class token) or from a pooled mean is unchanged by shuffling the other tokens. "Dog" receives the same vector in both sentences, whatever the depth.

Yun et al. [Theorem 2](https://arxiv.org/pdf/1912.10077) (p. 4): transformers without positions, two heads of size 1 and hidden width 4, approximate in L^p any continuous compactly supported *equivariant* map R^{d×N} → R^{d×N}, with enough depth. [Theorem 3](https://arxiv.org/pdf/1912.10077) (p. 4): with a trainable table E added to the input, they approximate any continuous map on a compact domain. So equivariance is the only restriction in that sense, and an added table removes it. Both are existence results with depth that grows with the accuracy; they say nothing about training.

## 3. What a causal mask reveals

With a causal mask, row n attends to tokens 1..n. Then ΠA Π^⊤ is no longer lower triangular, so the proof fails.

**Proposition** (ours, immediate). One causal attention layer without positions computes
  o_n = Σ_{j≤n} e^{s(x_n, x_j)} v(x_j) / Σ_{j≤n} e^{s(x_n, x_j)},
a function of the query token x_n and the *multiset* {x_1..x_n}, and in fact only of the relative frequencies in it. So permuting x_1..x_{n−1} leaves o_n unchanged: one layer cannot tell "dog bites man" from "bites dog man" at the last row [script §1: both (0.578, 0.845)].

- The two sentences do get different "dog" rows once masked: (1,0) when first, (0.845, 0.578) when last [script §1].
- **Depth sees order.** Layer-1 outputs of earlier tokens depend on their own prefixes, so layer 2 receives a multiset that depends on the order.
- **Position leaks only through distinct tokens.** If all tokens are equal, all rows are equal at layer 1 and, by induction, at every layer [script §2]. With a unique BOS token, take W_Q = 0 (uniform attention) and a value that is 1 on BOS and 0 elsewhere: the head outputs 1/n [script §2]. This is [Kazemnejad et al., Theorem 1](https://arxiv.org/pdf/2305.19466) (appendix C.1, pp. 19-20): the first causal layer can recover absolute position. Their Theorem 2: later layers can then produce scores f_content(q,k) + f_rel(n − m) (p. 6). Existence, not what training must do.
- **Experiments.** [Haviv et al.](https://arxiv.org/pdf/2203.16634) (pp. 2-4): causal LMs without positions reach validation perplexity 20.97 on WikiText-103 (learned 20.42, sinusoidal 20.16, ALiBi 19.71) and 13.10 on the Pile at 1.3B (13.05, 12.93, 12.51). At 125M the gap is larger: 22.15 against 22.04, 21.49, 19.94 (Table 2). A probe recovers absolute position from hidden states within four layers. Bidirectional masked LMs without positions fail: perplexity 147.18 against about 4.0 to 4.1 (Table 4, p. 5). Their conjecture that the model reads the number of attendable tokens is a conjecture. Shuffling the prefix raises the next-token loss from about 4 to 11; this shows the model uses order, not how it gets it.

So the claim "attention needs positions" holds for unmasked (encoder) attention and for one layer's view of earlier tokens, not for a deep causal stack.

Figure `nope-probe`.

## 4. Absolute encodings

A row that depends only on the position is added: x_n ← x_n + p_n, p_n ∈ R^d. The same row for every position fixes nothing (the revision question). The old chapter's rows (0,0), (0.5,0), (1,0) give dog first (1.226, 0.726), dog last (1.841, 0.279) [script §1].

**Learned table.** p_n is a parameter, L×d numbers (1024 × 768 = 786,432). Used by GPT-1, BERT, ViT, GPT-3. No row exists beyond L.

**Sinusoidal** ([p. 6](https://arxiv.org/pdf/1706.03762); Murphy PDF pp. 558-559). With ω_i = 10000^{−2i/d}, i = 0..d/2−1: p_{n,2i} = sin(ω_i n), p_{n,2i+1} = cos(ω_i n). Wavelengths from 2π to about 10000·2π.

**Proposition.** p_m^⊤ p_n = Σ_i cos(ω_i (n − m)). *Proof.* sin a sin b + cos a cos b = cos(a − b). ∎ At offset 0 the value is d/2.

So the table's Gram matrix is a **stationary kernel**: a function of the offset alone, the cosine transform of the measure putting mass 1 on each ω_i. Bochner's theorem (`kernel-approximation`) says every continuous stationary positive-definite kernel is such a transform. Sinusoidal rows share the mechanism of random Fourier features with fixed, not random, frequencies.

**One matrix moves the table.** p_{n+k} = D^k p_n, D block diagonal with 2×2 blocks [[cos ω_i, sin ω_i], [−sin ω_i, cos ω_i]] (order sin, cos). So p_n = D^n p_0: the sinusoidal table is one vector rotated n times. RoPE applies such rotations to the *content* and not to a fixed vector. This is the bridge between sections 4 and 7.

## 5. Cross terms

With q_m = W_Q(x_m + p_m), k_n = W_K(y_n + p_n) and M = W_Q^⊤W_K:
  q_m^⊤k_n = x^⊤My + x^⊤M p_n + p_m^⊤M y + p_m^⊤ M p_n.
The second term depends on what the query token says and where the key stands; the third the reverse. The last is offset-only if M commutes with D (for example M = I), not for general M.

Numbers with d = 4, ω = (1, 0.01), offset −2 throughout [script §5]:

| (m,n) | p_m^⊤p_n | (x+p_m)^⊤(y+p_n), x=(1,0,1,0), y=(0,1,0,1) | p_m^⊤ diag(2,1,1,1) p_n |
|---|---|---|---|
| (3,1) | 0.584 | 1.445 | 0.702 |
| (13,11) | 0.584 | 1.592 | 0.164 |
| (103,101) | 0.584 | 1.615 | 0.865 |

A model can learn to make content and position directions nearly orthogonal, but nothing enforces it. Also the value v = W_V(x+p) carries position into the output. Tempting and wrong: "the sine table gives relative scores". It gives relative dot products *of the table*, not of the layer's queries and keys.

## 6. Relative scores by an additive bias

Keep content in q, k, v and add a term to the score:
  a_{mn} = q_m^⊤k_n/√d_h + b(n − m).
It is offset-only by construction, for any b, and it leaves values free of position. This is the simplest repair; state it before rotations.

- **Shaw et al.** (pp. 2-3): e_{ij} = x_iW^Q (x_jW^K + a^K_{ij})^⊤/√d_z and z_i = Σ_j α_{ij}(x_jW^V + a^V_{ij}), with a_{ij} = w_{clip(j−i,k)}, 2k+1 learned vectors. The score term q^⊤a^K depends on query content and offset, so it is richer than a scalar. Stored once across heads and batches it needs O(N² d_a) space, and is computed as N separate multiplications. About 7% fewer steps per second. BLEU EN-DE/EN-FR: base 26.5/38.2 → 26.8/38.7; big 27.9/41.2 → 29.2/41.5 (Table 1, p. 4). Clipping: k=0 gives 12.5, k=1 25.5, k≥2 25.8-25.9 (Table 2). Value term alone 25.3; key term alone 25.8 (Table 3).
- **T5** (p. 5): one learned scalar per head and offset bucket, shared across layers, 32 buckets growing logarithmically up to offset 128, everything beyond shares one. Reference code ([Hugging Face `modeling_t5.py`](https://github.com/huggingface/transformers/blob/main/src/transformers/models/t5/modeling_t5.py), `_relative_position_bucket`): in the causal (decoder) case distances 0..15 get their own bucket, then 16-18, 19-20, ..., 99-112, and ≥113 share bucket 31 [script §6]. The paper says 128; the code's last bucket already starts at 113. Encoders split the 32 buckets between the two signs.
- **ALiBi** (pp. 5-6): b = −μ_head · (m − n) for n ≤ m, no parameters; slopes μ = 2^{−8i/h}, i = 1..h, so for h = 8: 1/2, 1/4, ..., 1/256 [script §6]. The bias is **not** divided by √d_h (footnote 10). No added position vectors. Implemented inside the attention mask.

A bias b(m − n) with b → −∞ makes distant weights vanish (a soft window). ALiBi's slope 1/2 at distance 20 subtracts 10, a factor e^{−10} ≈ 4.5×10^{−5} on the unnormalised weight (ours).

Figure `alibi-bias`.

## 7. Rotary encoding (main result)

### 7.1 Setup

Now put position into the comparison itself. Column vectors q, k ∈ R^{d_h}. Query position m, key position n, both in {0, ..., L−1}, L ≥ 2. Apply linear maps that depend on position and **not on content**: q → P_m q, k → S_n k. Normalise P_0 = S_0 = I.

**Requirement (offset only).** There is G with q^⊤P_m^⊤S_n k = q^⊤G(n − m)k for all q, k, m, n; that is, P_m^⊤S_n = G(n − m).

State what is assumed: linearity, independence of content, the plain dot product afterwards, and that the identity holds for *all* q, k. A bias (6) and an affine map are outside the first form.

### 7.2 Theorem and proof

**Theorem.**
(a) The requirement holds iff there is one invertible A with S_n = A^n and P_m = (A^{−⊤})^m. Then G(s) = A^s.
(b) If also the key maps preserve length (‖S_1 k‖ = ‖k‖ for all k), then A is orthogonal and P_m = S_m = A^m.
(c) Every orthogonal A equals O D O^⊤ with O orthogonal and D block diagonal: 2×2 rotations R(θ_i), θ_i ∈ (0, π), and entries +1 and −1.
(d) Then q^⊤A^{n−m}k = (O^⊤q)^⊤ D^{n−m} (O^⊤k).

*Proof of (a)* (ours in this integer, two-map form; group argument as in STRING).
1. m = 0: P_0 = I gives S_n = G(n).
2. n = 0: S_0 = I gives P_m^⊤ = G(−m).
3. So the requirement reads G(−m) G(n) = G(n − m), and G(0) = I.
4. Let A = G(1). With m = n = 1: G(−1) A = I, so A is invertible and G(−1) = A^{−1}.
5. With m = 1: G(n−1) = A^{−1}G(n), so G(n) = A G(n−1), hence G(n) = A^n for 0 ≤ n < L.
6. With n = 1: G(1−m) = G(−m) A, so G(−m) = G(−(m−1)) A^{−1}, hence G(−m) = A^{−m}.
7. So S_n = A^n and P_m = G(−m)^⊤ = (A^{−⊤})^m. Conversely (A^{−⊤})^{m⊤}A^n = A^{n−m}. ∎

*Proof of (b).* S_1 = A preserves length, so A^⊤A = I, so A^{−⊤} = A. ∎

*Proof of (c)* (standard real normal form; [appendix] if long). C = A + A^⊤ = A + A^{−1} is symmetric and commutes with A. Take a unit eigenvector v of C with Cv = cv. Multiplying by A: A²v − cAv + v = 0, so W = span{v, Av} is mapped into itself by A. On W, A is an isometry of a line (±1) or of a plane: a rotation, or a reflection, which is diag(1, −1) in a suitable basis. Since AW = W and A is orthogonal, A also maps W^⊥ to itself (⟨Au, w⟩ = ⟨u, A^{−1}w⟩ = 0). C restricted to W^⊥ is again A + A^{−1}; induct on the dimension. ∎

*(d)* is substitution. ∎

**The absorbed basis.** q = W_Q x, so O^⊤q = (O^⊤W_Q)x, another learned projection. Every such score family is reproduced by the block form D with other W_Q, W_K. So the only choices left are **the angles θ_i and the number of +1 and −1 entries**. (STRING p. 5 makes this observation; they note that with nonlinearities between projection and dot product, as in linear attention, the basis is not absorbed.) Ours, a caveat: the *function class* is the same, but a coordinatewise optimiser such as Adam need not follow the same path in a rotated basis.

**Two conditions that can be dropped** (ours).
- *Without P_0 = S_0 = I* (both invertible): apply the theorem to P_m P_0^{−1}, S_n S_0^{−1}. The score is (P_0q)^⊤A^{n−m}(S_0k), again absorbed by the projections.
- *Causal attention only needs n ≤ m.* Write H(j) = G(−j). Taking n = 0 gives P_m^⊤ = H(m); m = n gives H(n)S_n = I, so S_n = H(n)^{−1}; then the requirement reads H(m)H(n)^{−1} = H(m−n), so H(m) = H(m−n)H(n) and H(j) = H(1)^j. Same conclusion with A = H(1)^{−1}.

**Degrees and signs.** θ = 0 (two +1 entries) is a pair that ignores position. A single −1 entry gives the factor (−1)^s, a legitimate solution that RoPE does not use. θ and 2π−θ give conjugate blocks, the same after a change of basis, so θ ∈ [0, π] suffices for the function class. If positions are real numbers and G is continuous, G(t) = exp(tL), with L skew in case (b); −1 entries then come only in pairs (angle π).

### 7.3 What lies outside length preservation

A may stretch or shear.
- **Decay and growth.** A = ξ^{−1}R(θ): keys ξ^{−n}R(nθ)k, queries ξ^{m}R(mθ)q, score ξ^{m−n} q^⊤R((n−m)θ)k [script §12]. With ξ < 1 the score's envelope decays geometrically in the distance. This is **xPos** ([Sun et al.](https://arxiv.org/pdf/2212.10554), sec. 3.2 and Algorithm 1, pp. 3-4): per pair ζ_i = (i/(d_h/2) + γ)/(1 + γ), stronger decay for fast pairs, θ_i unchanged; Q gets ζ^m, K gets ζ^{−n}. Cost: factors like ζ^{−n} grow without bound and can overflow low precision (they chose γ for fp16 up to n = 8192, p. 4). Note: their eq. 6 prints a conjugate-free form that reads inconsistently with Algorithm 1; follow the algorithm.
- **Shear.** A = [[1,1],[0,1]] still satisfies P_m^⊤S_n = A^{n−m} with P_m = (A^{−⊤})^m ≠ S_m [script §4]: the two maps differ. A = [[1,β],[0,1]] on two extra coordinates, with query (q,1,0) and key (k,0,1), adds β(n − m) = −β(m − n): ALiBi as an instance [script §4] (published: [GRAPE](https://arxiv.org/pdf/2512.07805) sec. 4).

### 7.4 The block form, its cost and the code

A head of even width d_h splits into d_h/2 pairs (a, b). Position m rotates pair i by mθ_i:
  (a, b) → (a cos mθ_i − b sin mθ_i,  b cos mθ_i + a sin mθ_i).
Apply to q and k; leave v alone. In complex form, pair = z, rotation = multiplication by e^{imθ_i}, and
  q^⊤R((n−m)θ)k = Σ_i |q_i||k_i| cos((n−m)θ_i + φ_{k,i} − φ_{q,i}),
with φ the starting angle of the pair. RoFormer's θ_i = 10000^{−2i/d_h} (eq. 15, p. 5, indices shifted), from the sinusoidal table. The paper does not derive this choice.

**Cost.** 4 multiplications and 2 additions per pair, 3d_h flops per vector. No parameters. With h=32, d_h=128, N=4096, one layer: about 1.0×10^8 flops to rotate Q and K against about 6.9×10^10 for the scores, a ratio near 1/680 [script §14]. Storing the d_h×d_h matrix would be wasteful: it is zero outside the blocks (RoFormer eq. 34, p. 7).

**KV cache.** A key's rotation depends on its own position, fixed once written, so rotate once and store. Exception: schemes that rescale positions with the current length (dynamic scaling) must store unrotated keys ([YaRN p. 6](https://arxiv.org/pdf/2309.00071)).

**Scale.** Rotation preserves ‖q‖, ‖k‖. For independent q, k with zero-mean isotropic unit-variance coordinates, the rotated dot product still has variance d_h, so the divisor stays √d_h (ours, standard).

**Pairing conventions [appendix].** Meta's reference ([`llama/model.py`](https://github.com/meta-llama/llama/blob/main/llama/model.py), `apply_rotary_emb`) pairs neighbours (0,1), (2,3) through `view_as_complex`. Hugging Face ([`modeling_llama.py`](https://github.com/huggingface/transformers/blob/main/src/transformers/models/llama/modeling_llama.py), `rotate_half`) pairs feature i with i + d_h/2. They agree after permuting features [script §13], so weights ported between them need that permutation on the rows of W_Q and W_K (part (d) of the theorem with O a permutation). Both pass the shift test, so it cannot detect a wrong pairing: compare rotated vectors with the source implementation.

```python
# adjacent pairs, x: [..., N, d_h], theta: [d_h/2], positions m: [N]
ang = m[:, None] * theta                      # [N, d_h/2]
a, b = x[..., 0::2], x[..., 1::2]
x = stack((a*cos(ang) - b*sin(ang), b*cos(ang) + a*sin(ang)), -1).flatten(-2)
```

### 7.5 Worked example

One pair, θ = 90°, q = (2,1), k = (1,3) (ours, [script §3]). Rotating k by 90° gives (−3,1). Scores q^⊤R(sθ)k for s = 0,1,2,3: k→(1,3): 5; (−3,1): −5; (−1,−3): −5; (3,−1): 5. So a(s) = 5cos(sπ/2) − 5 sin(sπ/2): period 4, and a(−1) = 5 (the key one place before the query). (m,n) = (1,0) and (8,7) both give 5; (0,1) and (7,8) both −5.
Three keys (1,3), (2,1), (0,1) at positions 0,1,2 and the query at position 2: scores (−5, 0, 1); with divisor √2 the weights are (0.0095, 0.327, 0.663). Add 100 to every position: identical.

## 8. Choosing the frequencies

**Period.** Pair i repeats after 2π/θ_i tokens (integer offsets give aliases when this is not an integer; θ and θ + 2π are indistinguishable).

| d_h, base | shortest | median | longest | pairs with period > 4096 |
|---|---|---|---|---|
| 64, 10⁴ | 6.3 | 550 | 47,117 | 9 of 32 |
| 128, 10⁴ | 6.3 | 586 | 54,410 | 18 of 64 |
| 128, 5×10⁵ | 6.3 | 4,031 | 2,559,196 | 32 of 64 |

[script §7]. Llama 3 uses base 500,000 to support longer contexts ([p. 7](https://arxiv.org/pdf/2407.21783)).

**Resolution.** One step turns pair i by θ_i, moving a unit vector a chord 2 sin(θ_i/2). Fast pairs separate neighbours and repeat quickly; slow pairs barely change between neighbours and separate far offsets. One pair cannot tell s from s + period.

**What the sum can express.** **Proposition** (ours, standard Vandermonde). For p distinct θ_i ∈ (0, π), any values at 2p consecutive offsets can be produced by some q, k. *Proof.* a(s) = Σ_i (α_i cos sθ_i + β_i sin sθ_i) with α_i, β_i set freely by the pairs (q_i = (1,0), k_i = (α_i, β_i)). The 2p functions e^{±isθ_i}, s = 0..2p−1, form a Vandermonde matrix with distinct nodes, so it is invertible. ∎ Example: θ = (0.5, 1.3, 2.4) can place a single spike at offset 3 among 0..5 [script §9]. So the angles φ of q and k choose where a head's score peaks; nothing forces the peak to offset 0. The same freedom causes trouble outside the window (9).

**No decay.** **Proposition** (ours, standard compactness). Let A be orthogonal, ε > 0, N_0 ≥ 1. There is s ≥ N_0 with ‖A^s − I‖ < ε. *Proof.* The powers A^{jN_0}, j = 1, 2, ..., lie in the compact orthogonal group, so two of them, j < j', are within ε. Multiplying by A^{−jN_0}, which preserves the norm, gives ‖A^{(j'−j)N_0} − I‖ < ε. ∎ Hence |a(s + t) − a(t)| < ε‖q‖‖k‖: a RoPE score returns arbitrarily close to every earlier value and tends to a limit only if it is constant. With θ = (1, 0.01) and aligned unit pairs (maximum 2), the score exceeds 1.99 again at s = 622, 1263 and 100,531 [script §8]. With many frequencies the return times become astronomically long: the all-ones-per-pair score for d_h = 64 is 32, 30.9, 21.1, 17.9, 8.9, 1.6 at s = 0, 1, 10, 100, 1000, 10⁴ [script §8].

**RoFormer's "long-term decay"** (sec. 3.4.3, p. 8). With h_i = q_i k_i^* and S_j = Σ_{i<j} e^{i(m−n)θ_i}, Abel summation gives |Σ h_i e^{i(m−n)θ_i}| ≤ max_i |h_{i+1} − h_i| Σ_i |S_{i+1}| (eqs. 36-37). Figure 2 plots the average of |S_i|, which trends downward, with ripples, over offsets up to 256. It is an upper bound containing a content factor; individual scores oscillate (in the example 7.5 they are ±5 forever). [Chen et al.](https://arxiv.org/pdf/2306.15595) (p. 3) call the bound loose and possibly vacuous. Figure `rope-bound`.

The observed trend for generic vectors is real: many incommensurate phases tend to cancel. State it as a tendency of an average, not a property of the model.

## 9. Length generalisation

**Vocabulary.** *Interpolation*: evaluate within the training length L. *Extrapolation*: at L' > L. An offset-only score is defined for all offsets, which promises nothing about their values: offsets above L never occurred in training, and slow pairs reach combinations of angles never seen.

**Why scores can blow up.** Fit 64 frequencies (base 10⁴) by least squares to random values in [−1, 1] at offsets 0..2047: the fit stays below 0.6 in the window, including at half offsets, but reaches 3.6×10^8 beyond it, because the coefficients needed are of size 10^8 [script §10, three seeds give 4×10^7 to 1×10^9]. Truncating small singular values gives 30 instead: the size depends on the fit. This reproduces the construction of [Chen et al. Fig. 2](https://arxiv.org/pdf/2306.15595) (p. 4). It shows what the class of functions permits; trained q and k need not be like this. Figure `interpolation`.

**Position Interpolation** (same paper, secs. 2.3 and 3). Replace position m by mL/L', so no offset exceeds those of training. Theorem 2.1 (p. 5): between integer offsets s_1, s_2 the score differs from linear interpolation by at most d max_j|h_j| (s − s_1)(s_2 − s)/(8 ln c), c = base. LLaMA 7B (L = 2048), PG19 perplexity (Table 1, p. 7): unmodified 7.20 at 2048, > 10³ at 4096 and beyond; fine-tuned with PI to 16k: 6.82 at 8192, 6.83 at 16384; to 32k: 6.77 at 32768; direct fine-tuning to 8k: 7.69 at 8192. Without any fine-tuning PI gives 16.10 at 8k and 112.13 at 16k (Table 3). These are **perplexities**. Passkey retrieval (a task, Table 4, p. 8): effective window 2048-2560 for direct fine-tuning to 8k, the full 8192/16384 with PI after 200+ steps.

**Encodings compared, perplexity** (ALiBi, WikiText-103 development set, 247M, Tables 2-3, p. 19; lower is better):

| trained on 512, evaluated at | 512 | 1012 | 2512 | 5512 |
|---|---|---|---|---|
| sinusoidal | 20.05 | 43.54 | 132.41 | 240.44 |
| RoPE | 20.07 | 21.37 | 31.58 | 43.14 |
| T5 bias | 19.65 | 18.79 | 20.41 | 29.54 |
| ALiBi | 19.73 | 18.73 | 18.41 | 18.36 |

Trained on 1024: RoPE 19.33 at 1024, best 19.18 at 1124, 31.17 at 2024, 48.31 at 5024; sinusoidal 19.34, 51.09 at 2024; T5 18.80, 18.34 at 2024; ALiBi 18.66, 18.05, 17.92 at 5024. ALiBi trained on 512 scores 18.40 at 3072, better than sinusoidal trained on 3072 (18.67). RoPE's implementation here was later made faster (footnote 5); only speed is affected. Figure `alibi-extrapolation`.

**xPos** (Table 2, p. 6, trained on 1024, arXiv documents; lengths 256/512/1024/2048/4096): sinusoidal 46.34/36.39/29.94/132.63/1283.79; ALiBi 37.66/29.92/24.99/23.14/24.26; RoPE 38.09/30.38/25.52/73.6/294.45; xPos 34.3/27.55/23.31/21.6/20.73. The longer lengths use **blockwise causal attention** (a window), which is part of the result: without it xPos perplexity rises by about 1 at 2048 and 8 at 4096, and RoPE's "explodes" (p. 7). So xPos's extrapolation is not from the decay alone.

**Larger model, perplexity** (Kazemnejad et al., 1B trained at 1024 on StarCoder data, Table 3, p. 29, bucket of documents 1750-2000 tokens): context 1024: NoPE 2.44, ALiBi 2.48, RoPE 2.39; context 1400: 2.40, 2.60, **248.7**; context 1600: 4.58, 4.11, 2054. So RoPE breaks just past the training length, NoPE and ALiBi hold to about 1.5L and then degrade too.

**Tasks** (Kazemnejad et al., small models trained from scratch, ten tasks, three seeds; [Figure 3, p. 5](https://arxiv.org/pdf/2305.19466), values read off the figure, approximate). All encodings are near perfect at training lengths. Copy (trained to 20), at length 40: NoPE about 0.96, T5 about 0.2, ALiBi, RoPE and learned absolute 0; already at 24 RoPE and absolute are 0. Reverse at 28: NoPE about 0.8, T5 0.7, ALiBi, RoPE, absolute 0. Addition (trained to 8) fails for all by length 10. PCFG: all alike. Overall ranking: T5 bias and NoPE first, ALiBi middle, RoPE and absolute last (p. 5). Their attention analysis finds NoPE's patterns closest to T5's. They also report that 1B models with RoPE, ALiBi and NoPE give the same downstream accuracy when task lengths are within training length (p. 9). Figure `tasks`.

**How to read the disagreement.** Perplexity on natural text averages over tokens that mostly need nearby context, so a method that forgets distant tokens (ALiBi, a window) can score well without using them; the authors say this (p. 9, "Perplexity vs. downstream performance"; they cite that a window reproduces ALiBi's gain, not opened). Tasks such as copying require the distant token. Say "ALiBi extrapolates in perplexity", never "ALiBi extrapolates".

**Extension methods [appendix].**
- **NTK-aware** ([YaRN appendix A.2](https://arxiv.org/pdf/2309.00071), p. 13): raise the base to b' = b·s^{|D|/(|D|−2)}, s = L'/L, |D| = d_h: the slowest pair is stretched by s, the fastest unchanged.
- **NTK-by-parts** (sec. 3.2, pp. 4-5): with r = L/λ rotations per training window, scale pair frequency by (1−γ(r))/s + γ(r), γ = 0 for r < α, 1 for r > β, linear between (α = 1, β = 32 for LLaMA).
- **YaRN** (secs. 3.2-3.3, p. 6): by-parts plus multiply the logits by 1/t with √(1/t) = 0.1 ln s + 1. Fitted on LLaMA, not derived.
- Ablation, LLaMA 7B, no fine-tuning, perplexity on long Proof-pile documents at context 8192 with s=4: PI 6.18, NTK-aware > 101 (at 8192; 4.27 and 3.84 at 2048, 4096), by-parts 4.11, YaRN 3.65; original 4.05 at 2048 (Table 5, p. 16). Fine-tuned YaRN 7B extended from 4k (Table 1, p. 8): 3.51 at 8k, 2.42 at 64k, with >101 at 128k for s=16. Passkey accuracy is in Figure 3.

## 10. Variants: when to choose which

| method | where position enters | parameters | offset-only score | beyond L | choose when |
|---|---|---|---|---|---|
| learned absolute | input | L·d | no | no row | fixed short length; images with a fixed grid |
| sinusoidal | input | 0 | table only | row exists, poor perplexity | cheap default, length ≤ L |
| Shaw | keys and values, all layers | (2k+1)·d_a | yes (content-dependent term) | clipped at k | relation-rich inputs; costs memory |
| T5 bias | scores, all layers | heads × 32 | yes | last bucket | length generalisation on tasks; costs speed (about 2× in ALiBi's runs; 8.7% in Narang et al., cited there) |
| ALiBi | scores, all layers | 0 | yes | recency bias | train short, evaluate perplexity long |
| RoPE | q, k, all layers | 0 | yes | needs rescaling | standard for LMs; keys cacheable; no bias matrix |
| xPos | q, k | 0 | yes, with decay | with a window | length extrapolation in perplexity |
| none (NoPE) | — | 0 | — | competitive | causal decoders only; fails bidirectionally; small models lose more |

Thresholds are from the evidence above, not laws. No controlled large-scale study ranking them all was found.

**2D [appendix].** An offset in Z² gives G(a+b) = G(a)G(b) on Z², so two commuting matrices: q → A_x^{x}A_y^{y}q. *Axial* RoPE gives some pairs to x, others to y; *mixed* RoPE turns every pair by θ^x_i x + θ^y_i y with learned θ, which can express diagonal directions ([Heo et al.](https://arxiv.org/pdf/2403.13298), sec. 3.2, pp. 5-6). General commuting form: STRING Def. 3.1, ComRoPE.

## 11. Evidence on RoPE itself

- RoFormer: WMT14 EN-DE BLEU 27.5 against 27.3 for the sinusoidal Transformer (Table 1, p. 9), a small difference from one setup. BERT pretraining with RoPE converges faster in MLM loss (p. 9).
- ALiBi Table 5: at the training length, RoPE is level with sinusoidal at 512 and 1024 (20.07/20.05, 19.33/19.34), slightly better at 3072 (18.57/18.67), and behind T5 bias (18.01) and ALiBi (17.60).
- Haviv shows that in causal LMs the choice matters little at the training length for large models (section 3).
So the evidence favours RoPE for convenience and relative structure more than for a large accuracy gain at fixed length.

## 12. What must survive from the old pages

- Section ids, `positions`: `bites`, `shuffle`, `stamp`, `waves`, `limits`. `rope`: `mixed`, `turn`, `prove`, `hold`. Keep them on whatever page holds the material (reader notes).
- `book/exercises/positions.yaml`: `positions` has `after: "stamp"` and recall on `shuffle`, `waves`; `rope` has `after: "turn"` (30° arrows, "90 degrees worth of positions": score 0, minus one at six steps, 1 at twelve) and recall on `turn`, `hold`.
- `checks/positions.py` reads the two SVG paths of the `waves` figure from `book/chapters/positions.mdx` (dot products of rows 10 and 30 at d = 64), its code block `waves(n, d)`, the dog/bites/man numbers, 786,432 and the slowest period 60,611 at d=512. `checks/rope.py` encodes the old 30° diagram coordinates, the peak one place back when the key starts 30° ahead, and the slowest period about 54,000 at d_h = 128. `checks/reader.mjs` opens `rope/<last section id>`.
- Figures: two inline SVGs (wave dot products; turned arrows). Keep both. No interactive figures.
- Old examples to keep: ferry phrase on page one and nine (motivation for 5, in technical terms); Check yourself items: remove position table from a ViT and shuffle patches (class prediction unchanged by the shuffle); why not the raw integer n (scale dwarfs features); rotate queries but not keys (score depends on m); rotate values too (weights equal, output carries absolute position); keys in KV cache; do positions change attention cost.
- Old text to fix: "An encoder without a mask gets no hint at all" is right. "The dog cannot tell whether it is biting" right only without a mask. The old `hold` statement about decay is consistent with 7.5 but its bound description should follow section 8.
- Outgoing links into these: `attention.mdx` (RoPE base raised 50-fold, Nakanishi), `kernel-approximation.mdx` (sinusoidal rows), `graph.ts` connections `positions`→`kernels`, `rope`→`dot`, `long-context`→`rope`.

**Suggested Check yourself** (ours).
- Which (P_m, S_n) give score ∝ (−1)^{n−m}? (A = −1.) Is it a rotation in one dimension? (No.)
- Time stamps are real numbers, not integers. What changes? (G(t) = exp(tL), no lone −1.)
- A head uses θ = 2π/8 only. Which offsets can it not separate? (Differences of multiples of 8.)
- Design a score decaying with distance from the theorem (7.3).

## Figures (`public/figures/positions/`, cropped from the PDFs, licences unchecked: record in `docs/reviews/positions.md`)

- `alibi-extrapolation.webp`: Press et al. 2022, Figure 1, panels stacked. "Perplexity against evaluation length for models trained at 512 and 1024 tokens. Sinusoidal and rotary rise steeply, T5 bias later, ALiBi stays flat. Perplexity, not a task."
- `alibi-bias.webp`: same paper, Figure 3. "The score matrix plus a fixed bias proportional to the distance." Map m to the head slope.
- `rope-bound.webp`: Su et al., Figure 2. "The average of the partial sums in the bound of eq. 37 against relative distance, a ripple with a downward trend. It is a bound factor, not a score."
- `interpolation.webp`: Chen et al. 2023, Figure 2, the extrapolation and interpolation panels. "A fitted RoPE score function bounded in [0, 2048] leaves the range by thousands beyond it; between integers it stays small."
- `tasks.webp`: Kazemnejad et al. 2023, Figure 3, panels rearranged into two columns. "Exact-match accuracy against problem length; grey is the training range. All fail somewhere outside it."
- `nope-probe.webp`: Haviv et al. 2022, Figure 2. "Error of a probe predicting absolute position, by layer. Without any encoding it falls from chance to near the learned table within a few layers."

## Not opened or not verified

- Su's blog posts (kexue.fm returned 403): whether an earlier matrix or uniqueness argument appears there is unknown.
- Gehring et al. 2017; Narang et al. 2021 (T5 speed figure, known only through ALiBi); the Chi et al. window study; GPT-NeoX and GPT-J partial rotation; Dai et al. Transformer-XL.
- The search for a published two-map version of the theorem was web search plus the papers listed; not exhaustive.
- Theorem 2.1 of Chen et al. was read, its proof not checked. STRING's proof takes a matrix logarithm step briefly ("clearly L must commute"); rely on our proof, not that line.
- Task accuracies are read from a figure. YaRN and interpolation numbers are from text layers of tables; compare with the page image before quoting more digits.
- No second textbook covers this topic; Bishop has no treatment used here.
