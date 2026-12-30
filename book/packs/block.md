# Source pack: `block` (The transformer block)

"Ours" marks a derivation, computation or counterexample made for this pack. None is claimed as new mathematics; the finisher should check it. Page numbers are PDF pages unless marked. Symbols follow `book/notation.md`: rows are tokens, `X` is N×d for one sequence, h heads, head width d_h, d = h·d_h.

## 0. Assignment

- `src/graph.ts`: tier 3, **full**, after `attention`. Title "The pre-LN transformer block". Question "How do attention, an MLP, normalisation and residual paths fit together?" Needs `attention`, `scaling`, `heads`, `masks`, `positions`, `transformer-mlp`, `residual`, `layernorm`. `vit`, `bert`, `gpt`, `clip`, `redundancy`, `pipeline-parallel` build on it. Recall links in graph: `prenorm`, `gpt2`, `transformer`, `vit`, `gpt3`; connection to `boosting` ("Each stage adds a correction to a running sum").
- Covers satellites `heads`, `transformer-mlp`, `rmsnorm`, `swiglu`. Their pages remain (section 12).
- `attention` owns the mechanism: scores, softmax, dilution, Q/K/V, kernel view, head-count experiment, rank collapse (`#limits`, "Averaging layer after layer"). `initialisation` owns residual gradients and layer norm. `vit` owns the convolution theorem. `structured` owns head pruning. `gpt` receives the core of `masks`.

### The entry, corrected

**Essence** (kept). A transformer block alternates two kinds of update to a table of tokens by features. Attention mixes rows with weights computed from the data, the MLP changes each row by one shared nonlinear function, and both add their result to a running sum.

**Question** (kept). Why these parts, in this arrangement, and what fails when one is removed?

**Main result** (kept, with conditions added). With its attention weights held fixed, head m maps X to A_m X W_V^m W_O^m, a Kronecker product of a token map and a feature map. An attention layer of h heads is therefore linear with Kronecker rank at most h (**h+1 with its residual path**), and the MLP is the same function on every row.

Corrections (details in the sections named):

1. **Residual connections do not by themselves prevent collapse.** Entry section 5 says the unrolled sum "prevents the collapse proved in `attention`". Dong et al. claim 3.1 only says there *exist* parametrisations with skips whose row differences do not shrink (e.g. W_V = 0). They call a lower bound an open challenge. Ours: with skips, uniform attention and identity value maps, the relative row difference still goes to zero (section 5). Skips make the collapse theorem inapplicable and empirically slow collapse a lot. **`book/chapters/attention.mdx` (the paragraph before "A row must sum to one") says "skip connections stop the collapse (claim 3.1)". That overstates the claim and should be fixed by whoever owns `attention`.**
2. **Yun's construction has no normalisation at all**, uses two heads of width 1, four hidden units, unbounded weights (softmax pushed to hardmax) and exponential depth, with error in L^p, p < ∞ (section 7). So "the combination is enough" is a statement about a norm-free network, not about pre-LN or post-LN blocks.
3. **Xiong's Theorem 1 gives upper bounds** (O(·)), at initialisation, last layer, single head, W_Q = W_K = 0 (section 6).
4. **The evidence on norm placement is mixed**: several translation studies find post-LN better at 6 layers or fewer when it trains (section 10).
5. **"One row of weights" arguments need fixed weights.** The old `transformer-mlp` page argues "no blend of rows helps, since a blend is linear once the weights are fixed". Weights are not fixed. The correct statement and proof are in section 4.
6. The entry's appendix item "head reshape test" conflicts with the rule that the chapter carry no head reshape. Leave it out of `block`; the existing sample stays on the `heads` page.

Credit: the Kronecker form is in Elhage et al. (2021). Cite it; do not present it as ours.

## 1. Introduction and history

### What to open with

The student has one attention head (`attention`): for each token, a weighted average of value vectors. Two things it cannot do, both proved below: use different weights for different features (section 3), and compute a new nonlinear function of a token's own features (section 4). Stacking layers then needs a way to keep information (section 5) and control scale (section 6).

**Core statement (suggested).** > **The block.** A transformer block keeps one row per token and adds two corrections to it in turn: attention mixes rows with data-dependent weights, and a single shared MLP rewrites each row by itself.

### Dated history

- **2007.** Mnih and Hinton's bilinear layer (credited by Shazeer p. 1; not opened).
- **2015/2016.** Residual connections (He et al.; not opened). Layer normalisation: [Ba, Kiros, Hinton 2016](https://arxiv.org/pdf/1607.06450). Gated linear units: Dauphin et al. 2016 (via Shazeer p. 1; not opened).
- **June 2017.** [Vaswani et al.](https://arxiv.org/pdf/1706.03762): encoder of N = 6 identical layers, each with multi-head self-attention and a position-wise feed-forward network, each sub-layer wrapped as LayerNorm(x + Sublayer(x)) (p. 3). d = 512, h = 8, hidden width 2048 (p. 5). Figure `encoder-2017.webp`. This is **post-LN**. The paper calls the unit a "layer"; "block" is later usage.
- **2018-2019.** Pre-LN appears in several systems. [Xiong et al.](https://arxiv.org/pdf/2002.04745) cite Baevski and Auli 2018, Child et al. 2019, Wang et al. 2019 (p. 2) and Vaswani et al. 2018, Klein et al. 2018 (p. 5). [Nguyen and Salazar](https://arxiv.org/pdf/1910.05895) credit Chen et al. 2018 (p. 1). [GPT-2](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (2019, §2.3, p. 4) moved layer norm "to the input of each sub-block, similar to a pre-activation residual network", added a final norm, and scaled residual-layer weights at initialisation by 1/√N, N the number of residual layers. **GPT-2 did not invent pre-LN.**
- **October 2019.** [RMSNorm](https://arxiv.org/pdf/1910.07467). **February 2020.** [SwiGLU](https://arxiv.org/pdf/2002.05202). **2020.** Universal approximation ([Yun et al.](https://arxiv.org/pdf/1912.10077)) and the norm-placement analysis (Xiong et al.).
- **2021.** [Elhage et al.](https://transformer-circuits.pub/2021/framework/index.html) (22 December) write heads as tensor products. [Dong et al.](https://arxiv.org/pdf/2103.03404) show what pure attention loses. Parallel sublayers: Wang and Komatsuzaki's GPT-J (2021; via PaLM, not opened).
- **2022-2023.** [PaLM](https://arxiv.org/pdf/2204.02311): SwiGLU and parallel sublayers. [LLaMA](https://arxiv.org/pdf/2302.13971): pre-LN with RMSNorm and SwiGLU (p. 3).

What changed since 2017, for one sentence in the introduction: the norm moved onto the branches, layer norm often lost its mean subtraction, and the ReLU MLP often became gated. The alternation of token mixing and feature mixing with residual sums stayed.

## 2. Token mixing and feature mixing

A token table X ∈ R^{N×d}. A linear map on the right, X ↦ XM (M ∈ R^{d×d}), recombines features and treats every row alike. A linear map on the left, X ↦ AX (A ∈ R^{N×N}), recombines tokens and treats every feature alike. All of the block is these two, plus nonlinearities:

| part | tokens | features | nonlinear in |
|---|---|---|---|
| attention head | A(X) X | X W_V W_O | A(X), a softmax of products of X |
| MLP | none | row by row | the activation |
| norm | none | row by row | the division by a statistic |
| residual | none | none | nothing |

**Definition.** F : R^{N×d} → R^{N×d} is *permutation equivariant* if F(PX) = P F(X) for every N×N permutation matrix P.

**Proposition (ours, standard; Yun prove it in columns-first form, Claim 1, pp. 3 and 13).** Without positions or a mask, every part of the block is equivariant, hence so is any stack. *Proof.* For a row-wise f applied to X, row i of f(PX) is f of row π(i) of X. For attention, Q, K, V of PX are PQ, PK, PV, so the score matrix is P Q K^⊤ P^⊤; a row softmax commutes with permuting rows and columns, giving P A P^⊤; then (P A P^⊤)(P V) = P A V. Sums and compositions of equivariant maps are equivariant. ∎

Order information must therefore enter through positions (`positions`) or a mask.

### Padding (one paragraph, from `masks`)

Sentences in a batch are padded to one length. A padding mask removes the padded key columns from every row of A by setting those scores to −∞ before the softmax, so the remaining weights are the softmax over the real keys. Setting the weight to zero after the softmax leaves the hidden score in the denominator: with scores (2, 1, s) the correct weights are (0.731, 0.269), while zeroing afterwards gives (0.665, 0.245) at s = 0 and (0.047, 0.017) at s = 5. Padded rows still produce outputs; the loss skips them. A row with no allowed key has no softmax and needs a convention. The causal mask and the library conventions belong to `gpt`.

## 3. Multi-head attention as a sum of Kronecker products (main result)

### Setting

Head m has W_Q^m, W_K^m, W_V^m ∈ R^{d×d_h} and W_O^m ∈ R^{d_h×d}, with
A_m = softmax(X W_Q^m (X W_K^m)^⊤ / √d_h) (rows sum to 1), M_m = W_V^m W_O^m ∈ R^{d×d}, rank M_m ≤ d_h.
The usual definition concatenates H_m = A_m X W_V^m and multiplies by W_O ∈ R^{h d_h × d}.

**Lemma (strips).** Write W_O as W_O^1, …, W_O^h stacked top to bottom, each d_h×d. Then [H_1 ⋯ H_h] W_O = Σ_m H_m W_O^m. This is block multiplication. ∎ [Elhage et al.](https://transformer-circuits.pub/2021/framework/index.html), section "Attention Heads are Independent and Additive", give the same identity and say the concatenated form is preferred because it gives one larger, faster matrix product. Vaswani p. 4-5 defines the concatenated form.

So MHA(X) = Σ_m A_m X M_m.

**Vectorisation.** Let vec stack the rows of an N×d table into a vector of length Nd. Then vec(A X M) = (A ⊗ M^⊤) vec X. *Proof.* (AXM)_{if} = Σ_{j,g} A_{ij} X_{jg} M_{gf}. Entry ((i,f),(j,g)) of A ⊗ M^⊤ is A_{ij} (M^⊤)_{fg} = A_{ij} M_{gf}. ∎ (With column stacking the order of the factors reverses. Elhage write (A ⊗ W_O W_V) x with vectors as columns, so their W_OV is our M^⊤.)

**Theorem.** For fixed weights A_1, …, A_h, the attention layer is the linear map vec X ↦ L vec X with L = Σ_{m=1}^h A_m ⊗ M_m^⊤.

*Proof.* Strips lemma, then vectorisation term by term. ∎

**Definition.** The *Kronecker rank* (relative to the N and d factors) of L ∈ R^{Nd×Nd} is the least r with L = Σ_{m≤r} B_m ⊗ C_m.

**Corollary (rank).** The layer has Kronecker rank at most h; with the residual path, I + L = I_N ⊗ I_d + Σ_m A_m ⊗ M_m^⊤ has rank at most h+1.

**Exact rank (ours; the standard rearrangement of Van Loan and Pitsianis, not opened).** Define R(L) ∈ R^{N²×d²} by moving the entry at ((i,f),(j,g)) to row (i,j), column (f,g). Then R(B ⊗ C) = vec(B) vec(C)^⊤, an outer product. R is linear and invertible as a re-indexing, so Kronecker rank of L = ordinary rank of R(L). Here R(L) = Σ_m vec(A_m) vec(M_m^⊤)^⊤. Hence the rank equals h exactly when the h matrices A_m are linearly independent **and** the h matrices M_m are linearly independent; otherwise it is smaller. ∎ Two identical heads give rank 1 for the pair.

Script (ran): N=5, d=6, h=3, d_h=2, random weights. Identity error 5e-15; rank of R(L) 3; with the skip 4; with two identical heads among three, 2; each M_m has rank 2.

### What each factor says

- **One head uses the same weights for every feature.** (A X M)_{if} = Σ_j A_{ij} (XM)_{jf}: the index f does not appear in A.
- Heads relax this to h independent weight rows per token. A head writes into the row space of W_O^m, of dimension at most d_h.
- The layer is **not** linear in X: A_m depends on X. Elhage: "A is the only non-linear part of this equation"; with attention patterns fixed, a head is linear (same page, "Observations about Attention Heads"). Kronecker rank is a statement about the map at fixed weights, not about the function X ↦ MHA(X).
- Also from that page: W_Q^⊤W_K and W_O W_V always act together, so keys and values are not identified by the function (any invertible change of basis between the two factors gives the same head). Their analysis is of **attention-only** models of up to two layers and ignores layer norm and biases ("Model Simplifications").

### Worked example (keep; ours, from the `heads` page)

Values v1 = (3, 1), v2 = (5, 7). Target (3, 7): feature 1 from token 1, feature 2 from token 2. One head with M = I reaches a v1 + (1−a) v2 only, the segment; its closest point is (4.8, 6.4), distance 1.90. Two heads of width 1, one per feature, with score gap 2 (softmax weight σ(2) = 0.8808 on the favourite) give (3.238, 6.285), distance 0.754; gap 4 (0.982) gives (3.036, 6.892), distance 0.114. In Kronecker terms: M_1 = diag(1,0), M_2 = diag(0,1), rank 2. Caveat: with trainable values one head could hit one target; the argument is about one set of matrices serving many inputs.

### Parameters and operations (ours; Vaswani p. 5 states the cost equivalence)

- Parameters without biases: 3 h d d_h = 3d² for Q, K, V; d² for W_O. Total 4d², independent of h.
- Multiplications per sequence: projections 3Nd², output Nd²; scores h·N² d_h = N² d; weighted values N² d. Total **4Nd² + 2N² d**, independent of h.
- What does depend on h: the attention tables hold h N² numbers.
- d = 512: 4d² = 1,048,576.

Variants that change these (key/value sharing) belong to `mqa`, `gqa`.

## 4. The position-wise MLP

### Definition

FFN(x) = max(0, x W_1 + b_1) W_2 + b_2 for one row x ∈ R^{1×d}, W_1 ∈ R^{d×d_ff}, W_2 ∈ R^{d_ff×d} (Vaswani p. 5, eq. 2; there also described as two convolutions of kernel size 1). The same weights serve every row; the matrices differ between layers. F(X) = FFN applied row by row, so ∂F(X)_i/∂X_j = 0 for i ≠ j.

### Why averaging values is not enough (complete proof, ours)

Call a layer *attention-only residual* if X ↦ X + Σ_m A_m X M_m, where each A_m has rows summing to 1 and may depend on X in any way. No MLP, no norm, no biases.

**Proposition.** Let all N rows of X equal x (in particular N = 1). After any number of attention-only residual layers, all rows equal x Π_{l=1}^{L} (I + Σ_m M_{l,m}), a linear function of x.

*Proof.* If all rows equal x, write X = 1x (1 the column of ones). Then A X = (A1)x = 1x = X, because the rows of A sum to 1. So one layer gives 1x + Σ_m 1 x M_m = 1 · x(I + Σ_m M_m), again with equal rows. Induct over layers. ∎

The attention weights have vanished from the formula: averaging equal values returns the value, whatever the weights. With biases in V or O the map is affine.

**Corollary (XOR).** No such network, of any depth, width or head count, followed by an affine readout, computes XOR of two flags on inputs whose rows are all the flag pair.

*Proof.* An affine g satisfies g(1,1) − g(1,0) − g(0,1) + g(0,0) = 0. XOR (0, 1, 1, 0 on (0,0), (1,0), (0,1), (1,1)) gives −2. The best least-squares affine fit is the constant 1/2, with mean squared error 1/4. ∎

**An MLP with two hidden units does it.** W_1 = [[1,1],[1,1]], b_1 = (0, −1), W_2 = (1, −2)^⊤, b_2 = 0:

| flags | sum | unit 1 = ReLU(sum) | unit 2 = ReLU(sum − 1) | output u1 − 2u2 |
|---|---|---|---|---|
| (0,0) | 0 | 0 | 0 | 0 |
| (1,0) | 1 | 1 | 0 | 1 |
| (0,1) | 1 | 1 | 0 | 1 |
| (1,1) | 2 | 2 | 1 | 0 |

Without ReLU and bias, the outputs are (0, −1, −1, −2): linear again.

Script (ran): MLP gives (0,1,1,0); best affine fit 0.5 everywhere, MSE 0.25; for 200 random 3-layer stacks (h=4, d_h=3, d=2) and N ∈ {1, 2, 7} with equal rows, the mixed difference is below 3e-15 relative.

**State the condition.** It matters. With one distinct second token (1, −1) in the sequence, the mixed difference of the first row's output is (−1.02, 2.77) for a random one-layer head, so attention *can* then be nonlinear in a token's features, through A(X). Positional rows that differ, or a layer norm, also break the hypothesis. So the claim is not "attention is linear". It is: attention has no built-in nonlinear function of a single token; whatever nonlinearity it has comes from comparing tokens. A second general limit: before W_O, each head's output row lies in the convex hull of the value rows, so no feature of a head's output leaves the range that feature has among the values.

### Script for section 4 (ours; ran)

```python
import numpy as np
rng = np.random.default_rng(0)
F = np.array([[0.,0],[1,0],[0,1],[1,1]]); y = np.array([0.,1,1,0])

# two hidden units
print(np.maximum(F @ np.ones((2,2)) + [0,-1], 0) @ [1,-2])          # [0 1 1 0]
# best affine fit
D = np.c_[np.ones(4), F]; fit = D @ np.linalg.lstsq(D, y, rcond=None)[0]
print(fit, ((fit - y)**2).mean())                                    # 0.5 everywhere, 0.25

def softmax(s):
    e = np.exp(s - s.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)

def mixed_difference(context):
    """Three residual averaging layers, four random heads each. Row 0 holds the flags."""
    layers = [[rng.normal(size=(4, 2, 2)) for _ in range(4)] for _ in range(3)]
    out = []
    for f in F:
        X = np.vstack([f, context(f)])
        for heads in layers:
            X = X + sum(softmax(X @ q @ (X @ k).T) @ X @ m for q, k, m, _ in heads)
        out.append(X[0])
    return out[3] - out[2] - out[1] + out[0]

print(mixed_difference(lambda f: np.tile(f, (6, 1))))   # zero to rounding: linear
print(mixed_difference(lambda f: [1., -1.]))            # not zero: a different token breaks it
```

### Width

The usual d_ff = 4d holds 2 d d_ff = 8d² weights against attention's 4d², two thirds of a block ([Geva et al.](https://arxiv.org/pdf/2012.14913) p. 1). Operations per token: 8d² for the MLP, 4d² + 2Nd for attention; equal at N = 2d (N = 1024 at d = 512).

Evidence for width (Vaswani Table 3, p. 9, English-German dev, base d = 512): d_ff = 1024 → BLEU 25.4 (53M parameters), 2048 → 25.8 (65M), 4096 → 26.2 (90M). Larger is better and costs more; this does not isolate width from parameter count.

Removing only the activation: W_1 W_2 is one matrix of rank at most min(d, d_ff); a wide, expensive linear map.

### Gating (details in section 9)

A gated MLP computes (SiLU(xW) ⊙ xV) W_2: one linear map proposes content, the other sets how much passes.

## 5. Residual updates

Pre-LN: x_l = x_{l−1} + u_l, where u_l is the output of sublayer l on the normalised x_{l−1}. Unrolling (induction; Murphy eq. 13.88, p. 481):

x_L = x_0 + Σ_{l=1}^L u_l, and ∂x_L/∂x_0 = I + Σ_l ∂u_l/∂x_0.

The identity term is there at any depth: a gradient path with no matrix on it. It does not guarantee the total gradient is large, since the other terms can cancel it. Elhage call this stream the *residual stream*: every layer reads it through a linear map and adds into it. Murphy p. 481: residual models have the same parameter count and are easier to train because gradients flow directly to earlier layers.

Consequences worth stating: a sublayer whose output weights are zero leaves the stream unchanged; deleting a block from a pre-LN stack removes one term (later terms change, since their inputs change).

### What this does to rank collapse

`attention` proves the collapse for attention without skips (Dong et al. Theorem 2.3, p. 5: doubly exponential in depth under a norm condition). With skips:

- **Claim 3.1** (p. 6): there exist infinitely many parametrisations with ‖res(X^L)‖ ≥ ‖res(X)‖ for all L, e.g. W_V = 0. Here res(X) is X minus its nearest matrix with identical rows. The reason given: the path that skips every layer is always present. The authors pose a tight lower bound as an open challenge.
- **It is not a guarantee (ours).** Take N = 4, every A uniform (J = 11^⊤/4, i.e. W_Q = 0) and M = I, so X ← X + JX. The mean row doubles each layer and the differences never change, so the relative residual ‖res X‖/‖X‖ halves in the limit each layer: 0.75 at layer 0, 0.035 at 5, 0.0011 at 10, 1e-6 at 20 (script), while the absolute residual stays 2.014.
- **MLPs** (§3.2, p. 7): collapse still follows a doubly exponential bound, but a larger Lipschitz constant of the MLP slows it. **Layer norm** (§3.3, pp. 7-8): does not mitigate it, since it acts as an input-dependent affine map on features.
- **Measured** (Fig. 2, p. 8; `dong-residual.webp`): relative residual by depth for BERT, ALBERT, XLNet, at initialisation and pretrained, over 32 text samples of 128 tokens. Without skips (SAN, SAN+MLP) it falls to near zero within a few layers. With skips it stays well away from zero in the full transformer at initialisation and in pretrained BERT and ALBERT. Note the honest exceptions: pretrained "SAN + skip" (no MLP) falls substantially, and removing parts from a *trained* model changes input distributions, which the authors flag (p. 9).

Safe wording: "Residual paths remove the premise of the collapse theorem and, in the tested models, keep tokens distinct; they do not prove that tokens stay distinct."

## 6. Placement of normalisation

Layer norm on a row x ∈ R^d: LN(x) = g ⊙ (x − μ)/σ + β, μ and σ the mean and standard deviation of the row (Ba et al.; Xiong p. 3).

- **Post-LN:** x' = LN(x + Attn(x)), y = LN(x' + FFN(x')).
- **Pre-LN:** x' = x + Attn(LN(x)), y = x' + FFN(LN(x')), and one final LN after the last block.

Figure `prenorm-layers.webp` (Xiong Fig. 1).

In pre-LN the stream is never rescaled (the identity path of section 5). In post-LN the stream passes through a norm after every sublayer, so the path from x_0 to the output is a product of normalisation Jacobians and scale factors.

**Worked trace (keep from `block`).** x = (3, −1, 3, −1): mean 1, std 2, LN = (1, −1, 1, −1) with g = 1, β = 0. Let attention answer (0, 2, 0, 0). Pre-LN stream: (3, 1, 3, −1). The MLP's copy is about (0.90, −0.30, 0.90, −1.51). Let it answer (0, 0, −1, 1): output (3, 1, 2, 0). The first feature is still 3. Post-LN would have normalised the stream itself after attention, turning that 3 into 0.90.

**A rough scale model (ours; keep).** Suppose each sublayer adds independent noise of unit variance per feature to a unit-variance signal. Pre-LN: coefficient of x_0 stays 1, variance 1 + L after L sublayers. Post-LN: each step divides by √2, so the coefficient is 2^{−L/2}: 0.71 after one, 1/4096 after 24. This is a model of an untrained stack, not a theorem; real updates are correlated with the stream.

### Xiong et al.: what is proved

Assumptions (p. 5): Xavier Gaussian initialisation; single-head attention; all of W_Q, W_K, W_V, W_1, W_2 are d×d; W_Q = W_K = 0 at initialisation, so attention is uniform; inputs Gaussian; derivatives of the loss bounded; hidden-state squared norms concentrate around their mean.

- **Lemma 2** (p. 6): post-LN, E‖input to the last norm‖² = (3/2)d at every layer. Pre-LN, (1 + l/2)d ≤ E‖x_l‖² ≤ (1 + 3l/2)d: it grows linearly with depth.
- **Lemma 3** (p. 6) prints an uncentred denominator. The proof (pp. 12-13) bounds the Jacobian of the bare normalisation by O(√d/‖x − mean(x)1‖₂). State the bound using the centred vector. See section 13 of the batch normalisation pack.
- **Theorem 1** (p. 5, with probability at least 0.99 − δ − ε/(0.9+ε)): for the last MLP's output weights in an L-layer model,
  post-LN: ‖∂L̃/∂W^{2,L}‖_F ≤ O(d √(ln d)); pre-LN: ≤ O(d √(ln d / L)).

Both are **upper bounds**. The mechanism: the final norm divides by the size of its input, which in pre-LN grows like √L. The statement about other layers (post-LN gradients large near the output and decaying downward, pre-LN nearly flat) is called "preliminary" by the authors (p. 6, supplement; not read).

**Measured** (p. 7, Fig. 3; `prenorm-gradients.webp`; German-English translation model at initialisation, 6+6 layers): post-LN expected gradients grow with layer index, to above 1 at layer 6; pre-LN stay roughly flat near 0.2-0.6. As size goes from 6-6 to 14-14, the last layer's gradient norm stays about 1.6 for post-LN and falls from about 0.31 to 0.13 for pre-LN. After warmup the post-LN gradients are very small.

**Training** (pp. 3-4, 7-8): IWSLT14 post-LN with Adam reaches BLEU 8.45 without warmup against about 34 with 4,000 warmup steps; with 500 warmup steps, 31.16 at lr 5e-4 and 2.77 at 1e-3. Pre-LN trains without warmup to about 34. BERT (p. 8): the text says post-LN reaches validation loss 1.69 at 500k updates and pre-LN a similar loss at 700k, and calls this a 40% speed-up of pre-LN. **The two update counts point the other way**, while Fig. 5a shows the pre-LN curve below post-LN. Do not quote these numbers.

**Which to use.** Pre-LN for deep stacks and training without careful warmup. Post-LN remains competitive or better in shallow encoder-decoders when it trains (section 10). No source gives a depth threshold as a law; Takase's observation is "ten or more layers ... often unstable" for post-LN (p. 1).

## 7. Expressive power: Yun et al.

[Yun, Bhojanapalli, Rawat, Reddi, Kumar, ICLR 2020](https://arxiv.org/pdf/1912.10077). They write tokens as **columns** (X ∈ R^{d×n}); translate: their n is our N, their m is d_h, their r is d_ff.

### The model assumed (pp. 3-4), exactly

- Attention: Attn(X) = X + Σ_{i≤h} W_O^i W_V^i X σ[(W_K^i X)^⊤ W_Q^i X], σ a softmax over keys (column-wise), **no 1/√d_h** (it can be absorbed into W_Q).
- Feed-forward: FF(X) = Attn(X) + W_2 ReLU(W_1 Attn(X) + b_1 1^⊤) + b_2 1^⊤. So both sublayers are residual.
- **No layer normalisation** (p. 3, stated as a simplification). No dropout.
- The proof also uses bias vectors in the query projections (footnote 1, p. 3).
- A block is one attention layer and one feed-forward layer; T^{h,m,r} is all compositions, with weights free to differ between blocks and unbounded in size.

### Statements

**Theorem 2** (p. 4). Let F_PE be the continuous permutation-equivariant functions R^{d×n} → R^{d×n} with compact support, and d_p(f, g) = (∫ ‖f(X) − g(X)‖_p^p dX)^{1/p}. For every 1 ≤ p < ∞, ε > 0 and f ∈ F_PE there is g ∈ T^{2,1,4} (two heads of width 1, four hidden units) with d_p(f, g) ≤ ε. None of h, d_h, d_ff depends on N or d. n ≥ 2 is assumed throughout (p. 3).

**Theorem 3** (p. 4). With a trainable positional encoding E ∈ R^{d×n} added to the input, the same holds for **every** continuous f on a compact domain, equivariant or not.

Entry wording "on a compact set in L^p" is right for Theorem 3; Theorem 2 is for compactly supported f.

### Proof idea, and the roles (pp. 5-8, 13-21)

Permutation equivariance cannot be escaped (p. 3), and the output of one token must depend on the whole input. Steps:

1. **Piecewise constant** (Lemma 8, p. 13). By uniform continuity, f is within ε/3 of a function constant on the cubes of a grid of side δ.
2. **Build a modified transformer** with hardmax in place of softmax and activations that are three-piece linear functions with a constant piece, using h = 2, d_h = 1, d_ff = 1:
   - *Quantise* (Lemma 5, p. 6, B.4 p. 15): δ^{-1} + d token-wise feed-forward layers in the main text (the appendix says about 1/δ+1 layers per coordinate) snap every input entry to the grid.
   - *Contextual mapping* (Lemma 6, p. 7, B.5 pp. 15-20): attention gives each token a scalar that is **distinct for every token and every different context**. Encode column j as u^⊤X_{:,j} with u = (1, δ^{-1}, …, δ^{-d+1}), a base-1/δ code. Two hardmax heads of width 1 form a "selective shift": they add (max − min of the codes) to exactly those tokens whose code lies in an interval (b, b'), and nothing to the others, because hardmax returns the arg max when the query is above the threshold and the arg min below it. Sweeping the interval over all δ^{-d} codes, one layer each, plus one last layer, produces the distinct values. Holds when all columns are distinct.
   - *Assign outputs* (Lemma 7, pp. 8, 20-21): token-wise layers map each distinct scalar to the desired output vector, and tokens of inputs with repeated columns or out-of-range entries to 0.
3. **Back to softmax and ReLU** (Lemma 9, p. 14): σ(λA) → hardmax as λ → ∞; a three-piece function is approximated by four ReLUs. Hence d_ff = 4 and **unbounded weights**.

Skips matter in the proof: by zeroing the other sublayer, several attention layers or several MLPs compose (p. 6). The division of labour is theirs: "self-attention layers compute precise contextual maps; feed-forward layers then assign the results ... to the desired output values" (p. 6).

**Why L^p and not uniform (ours reading of pp. 7, 15).** The constructed map jumps at cube boundaries, and inputs in cubes with two equal grid columns are sent to 0; the latter set has measure O(δ^d), which vanishes in an integral but not in a supremum.

### Cost and limits

Depth: δ^{-d} + 1 attention layers for Lemma 6 and O(n (1/δ)^{dn} / n!) feed-forward layers (p. 8). Exponential in dn. Yun argue the order of the parameter count cannot be improved for merely continuous targets, since one must memorise (output dimension)×(number of cubes)/n! numbers (p. 8). The theorem says nothing about training, generalisation, practical depth, normalised blocks, or what gradient descent finds. It is an existence theorem.

## 8. Parameters, operations and activation memory

Standard block, d_ff = 4d, no biases: attention 4d² + MLP 8d² = **12d²**. Norms add 2d (layer norm with gain and bias, per norm) or d (RMSNorm).

| model | 12 L d² | published |
|---|---|---|
| 2017 encoder layer, d = 512 | 3,145,728 | — |
| ViT-Base, L = 12, d = 768 | 84.9M | 86M (old page; ViT Table 1, not reopened) |
| GPT-3, L = 96, d = 12288 | 173.9B | 175B (old page; not reopened) |

The rest is mostly embeddings. PyTorch check (old `checks/block.py`): a `TransformerEncoderLayer(w, 8, 4w)` has 12w² + 13w parameters at w = 512.

**Operations per sequence (ours; multiplications, matrix products only):** 4Nd² + 2N²d (attention) + 8Nd² (MLP) = 12Nd² + 2N²d. Parameters 12d² are each used once per token.

**Activation memory per block (ours, analytic; for one sequence).** The backward rules need roughly: the sublayer inputs (Nd each), Q, K, V (Nd in total each), the attention weights (h N²), and the MLP's hidden values before or after the activation (N d_ff, = 4Nd). Weights grow as hN², the rest as Nd. Example d = 768, h = 12, N = 197: hN² = 465,708 numbers against Nd = 151,296. Fused attention kernels do not store A. What exactly a framework keeps varies; `checkpointing` owns this and its figure of about 20 tables per block (from the Scaling Book; not reopened).

## 9. Variants

| variant | changes | cost | use when | evidence |
|---|---|---|---|---|
| RMSNorm | drop mean subtraction and bias | d gains; one statistic | default in LLaMA-family decoders | BLEU on par; step time −7 to −9% in one Transformer |
| SwiGLU, width 8d/3 | gated MLP | same 8d² parameters and multiplies | quality at equal size | log-perplexity 1.636 vs 1.677 |
| Parallel sublayers | both read the same LN(x) | same counts, fused matmuls | large-scale training speed | 15% faster; small loss at 8B |
| Post-LN | norm on the stream | same | shallow encoder-decoders | section 10 |

### RMSNorm

[Zhang and Sennrich 2019](https://arxiv.org/pdf/1910.07467): y = g ⊙ x / RMS(x) (+ optional bias), RMS(x) = √((1/d) Σ x_j²). Keeps re-scaling invariance, drops re-centering invariance (p. 4, Table 1). Hypothesis of the paper: the former is what matters. On a mean-zero row LN and RMSNorm agree (g = 1, no bias). The output has Euclidean norm √d.

| row | layer norm | RMSNorm |
|---|---|---|
| (4,2,2,4) | (1,−1,−1,1) | (1.26, 0.63, 0.63, 1.26) |
| (40,20,20,40) | (1,−1,−1,1) | (1.26, 0.63, 0.63, 1.26) |
| (14,12,12,14) | (1,−1,−1,1) | (1.07, 0.92, 0.92, 1.07) |

Evidence: abstract reports comparable quality and running-time reductions of **7% to 64%** across models (mostly RNNs). For the Transformer on WMT14 English-German (Table 4, p. 7): LayerNorm 26.6 / 27.7 BLEU, 248 s per 1k steps; RMSNorm 26.8 / 27.7, 231 s (6.9% faster); no normalisation failed to train. LLaMA uses it at each sublayer input (p. 3). Zero row: add ε. Weight saving is negligible beside 12d².

### SwiGLU and the 2/3 width

[Shazeer 2020](https://arxiv.org/pdf/2002.05202): FFN_SwiGLU(x) = (Swish_1(xW) ⊙ xV) W_2, Swish_1(a) = SiLU(a) = a/(1+e^{−a}), no biases (eqs. 6, p. 2). Three d×d_ff matrices: 3 d d_ff = 8d² gives **d_ff = (2/3)·4d = 8d/3** (2048 for d = 768 in the paper, 10,922.7 at d = 4096). LLaMA uses (2/3)·4d (p. 3).

Table 1 (p. 2), T5 base (12+12 layers, d = 768), held-out log-perplexity at 524,288 steps, matched parameters and compute, lower is better: ReLU 1.677, GELU 1.679, Swish 1.683, GLU 1.663, Bilinear 1.648, ReGLU 1.645, SwiGLU 1.636, GEGLU 1.633. At 65,536 steps, four runs: ReLU 1.997 (0.005), SwiGLU 1.944 (0.010), GEGLU 1.942 (0.004). Downstream results "noisy" (p. 3). The paper gives no explanation: "we attribute their success, as all else, to divine benevolence" (p. 3). One architecture, one pretraining objective, single long runs.

Units (keep): gate inputs (2, 0, −2), SiLU = (1.762, 0, −0.238), content (1, 3, 2), products (1.762, 0, −0.477). The gate is not confined to [0,1]. Doubling x roughly quadruples a unit with a large positive gate input. Not all models keep 2/3: Mistral 7B uses 14336 at d = 4096, a factor 3.5 (old page; not reopened), giving 176,160,768 weights, 31% more than a ReLU MLP of width 4d.

### Parallel sublayers

y = x + MLP(LN(x)) + Attn(LN(x)) ([PaLM](https://arxiv.org/pdf/2204.02311) p. 5; [ViT-22B](https://arxiv.org/pdf/2302.05442) p. 2), against the serial x' = x + Attn(LN(x)), y = x' + MLP(LN(x')). (PaLM's printed serial formula drops the attention residual; use ours.) PaLM: roughly 15% faster training at large scale because the input matmuls of both sublayers fuse; small quality degradation at 8B, none at 62B, extrapolated to 540B. No numbers printed for the degradation. Cost in kind: the MLP no longer sees this block's attention output until the next block.

## 10. Evidence

### For

- **Rank collapse without skips** and its mitigation: section 5.
- **Pre-LN trains without warmup**: section 6; also [Nguyen and Salazar](https://arxiv.org/pdf/1910.05895): on five low-resource translation pairs, pre-LN averages +0.27 BLEU over post-LN with layer norm (Table 3, p. 5) and allows warmup-free training.
- **Depth helps up to a point** (Vaswani Table 3, p. 9): N = 2 layers BLEU 23.7, 4: 25.3, 6: 25.8, 8: 25.5. Head-count rows are cited by `attention`; do not repeat them.
- **MLP as key-value memory** ([Geva et al.](https://arxiv.org/pdf/2012.14913)): section 11 B.

### Against or qualifying

- Nguyen and Salazar, WMT14 English-German, base model (Table 6, p. 6): **post-LN 27.58, pre-LN 26.83** BLEU (published post-LN baseline 27.3).
- [Takase et al. 2022](https://arxiv.org/pdf/2206.00330) Table 1 (p. 6), WMT average BLEU: 6+6 layers post-LN 26.59 vs pre-LN 26.10; 18+18 layers post-LN **failed to train**, pre-LN 26.57, other fixes up to 27.30. Their reading: post-LN's LN causes vanishing gradients in lower layers; pre-LN is stable but weaker.
- So: placement is a trade of stability against final quality in some regimes. Neither Xiong's theorem nor the parts list predicts the quality gap.
- Ablations of whole components inside one trained-from-scratch model with matched budgets: we found none in the sources opened. Vaswani's Table 3 does not ablate residuals, norms or the MLP. Do not claim "removing X costs Y" beyond what section 5 shows.

### Heads after training (brief; `structured` and `heads` own it)

- [Michel, Levy, Neubig 2019](https://arxiv.org/pdf/1905.10650), no retraining. WMT encoder self-attention: only 8 of 96 heads cause a statistically significant change when removed, half of them an *increase* (p. 4). One head per layer suffices for most layers, but the last encoder-decoder layer loses 13.56 BLEU (Table 2, p. 4; base 36.05). Pruning by importance: up to 20% (WMT) and 40% (BERT) of heads without noticeable loss, then a sharp drop (p. 6, Fig. 3; `michel-pruning.webp`; dashed line = order by individual ablation, solid = gradient-based importance). Removing 50% of BERT's heads: up to 17.5% faster at batch 16-64, not at 1-4 (p. 7).
- [Voita et al. 2019](https://arxiv.org/pdf/1905.09418), with continued training under a relaxed L0 penalty: English-Russian, pruning 38 of 48 encoder heads costs 0.15 BLEU (p. 1). Important heads have roles: positional, syntactic, rare-word (pp. 3-6).
- [Olsson et al. 2022](https://arxiv.org/pdf/2209.11895): *induction heads* complete [A][B] … [A] → [B]. Causal evidence in small attention-only models, correlational in larger ones with MLPs; the authors call the general hypothesis preliminary (p. 1-2). Elhage (section "Induction Heads"): needs two layers of attention composed.
- The point for `block`: trained heads being redundant does not contradict the rank bound; h is a capacity, not what is used.

## 11. Appendix material

### A. Yun's selective shift (one paragraph of section 7 expanded)

ψ(Z; b) = e^{(1)} u^⊤Z σ_H[(u^⊤Z)^⊤(u^⊤Z − b 1^⊤)] (p. 15). For column j, the scores are (u^⊤Z_{:,k})(u^⊤Z_{:,j} − b) over keys k: if token j's code exceeds b, hardmax picks the largest code, otherwise the smallest. So ψ(Z; b) − ψ(Z; b') equals max − min on tokens with code in (b, b') and 0 elsewhere. Two heads.

### B. MLPs as key-value memories

FFN(x) = Σ_{u=1}^{d_ff} f(x · k_u) v_u + b_2, with k_u column u of W_1 and v_u row u of W_2 (Geva eq. 1, p. 2, in their notation f(x K^⊤)V). Same form as attention with learned fixed keys and values and no normalisation of coefficients. Geva credit Sukhbaatar et al. 2019 with the similarity (p. 2). Figure `geva-memory.webp` (p. 1).

Evidence: a 16-layer language model on WikiText-103, d = 1024, d_ff = 4096; 10 keys per layer (160 of 65,536) annotated by NLP graduate students on their top-25 trigger prefixes; at least one pattern found for every key, 3.6 on average; lower layers shallow, upper semantic (p. 3, Fig. 2). Values: the top token predicted by a value agrees with the next token of the key's top trigger far above chance only from layer 11, rising to about **3.5%** against 0.0004% for random (pp. 4-5). 10-50% of units are active on a given input (p. 6, Fig. 7). Small agreement rates: say "sometimes", not "values store the next word".

### C. Not included

No head reshape and no block implementation.

## 12. What must survive from the old pages

No interactive figures. Static SVGs and tables only. Code samples and numbers have checks in `checks/{block,heads,transformer-mlp,rmsnorm,swiglu}.py`; if a sample or number moves, move its check.

**Section ids** (keep on the page where they are):

| page | ids |
|---|---|
| `block` | `stack`, `wires`, `trace`, `fade`, `count` |
| `heads` | `corner`, `split`, `mix`, `need` |
| `transformer-mlp` | `gather`, `bend`, `alone`, `memory`, `budget` |
| `rmsnorm` | `half`, `why` |
| `swiglu` | `gate`, `budget` |
| `masks` (moving to `gpt`) | `leak`, `zero`, `triangle`, `opposite`, `hold` |

**`book/exercises/block.yaml` anchors and what they assume:**

- `block`: after `trace` ("Attention returns zeros... What does the MLP receive?" answer (1, −1, 1, −1)); recall `wires` (keep the stream free of norms), `count` (about 12d²).
- `heads`: after `corner` (values (3,1), (5,1)); recall `corner`, `split`.
- `transformer-mlp`: after `bend` (shift the threshold to 1.5; answer 1); recall `alone`, `budget`.
- `rmsnorm`: after `half`; recall `half`, `why`. `swiglu`: after `gate`; recall `gate`, `budget`.

**Keep in `block`:** the two-road figure (or `prenorm-layers.webp` in its place; then update the `wires` text), the trace numbers 3, −1, 3, −1 → (3,1,2,0), the revision prompt's numbers, the variance model (0.71, 1/4096, variance 25 at 24 sublayers), the zero-output-weights identity test with its PyTorch sample (inside `<CodeOnly>`; it uses the library layer), 12d², ViT-Base and GPT-3 estimates. Remove the sentence that points readers from that sample to a course exercise.

**Keep on satellites:** `heads` keeps the two-value figure, the strips identity, the reshape sample that it already has, pruning facts and the permute-heads check (`block` copies none of the reshape); it needs no survey. Other chapters link to `heads` for the mathematics of heads and to `block` for why norms sit inside the branches, so both must stay true. `structured` cites heads as a sum; `boosting` cites the running sum; `attention` and `clip` link `block`.

**Old statements to fix:** "A little distortion ... leaves nothing of the original row" (unsupported); "That is why ... GPT-2 moved the norm" framing must not imply invention; "No blend of rows will help either" (use section 4); the old claim that removing a residual path makes tokens indistinct is a tendency, not a theorem (section 5).

## 13. Figures (`public/figures/block/`)

| file | caption to use | source |
|---|---|---|
| `encoder-2017.webp` | The 2017 encoder layer, repeated N times: self-attention, then a feed-forward network, each followed by "Add & Norm". This is post-LN. | Vaswani et al., Fig. 1 (encoder half), p. 3 |
| `prenorm-layers.webp` | (a) Post-LN normalises the stream after each addition. (b) Pre-LN normalises only the copy entering each sublayer; the grey stream has additions only. | Xiong et al., Fig. 1, p. 2 |
| `prenorm-gradients.webp` | Expected gradients at initialisation. Top: by layer in a 6+6 model; post-LN (orange) grows toward the output, pre-LN (blue) is flat; after warmup (green) post-LN is tiny. Bottom: last-layer gradient against model size. Note the different vertical scales. | Xiong et al., Fig. 3, p. 7 (rearranged 2×2) |
| `dong-residual.webp` | Distance of the token rows from being identical, relative to their size, by layer. Zero means collapse. SAN = attention only; "transformer" has skips and MLPs. Top: at initialisation; bottom: trained. | Dong et al., Fig. 2, p. 8 (BERT and ALBERT columns) |
| `geva-memory.webp` | An MLP as memory: keys (rows of the first matrix) match the input; the coefficients weigh values (rows of the second). | Geva et al., Fig. 1, p. 1 |
| `michel-pruning.webp` | Quality as heads are removed without retraining: translation BLEU (top), BERT accuracy (bottom). Flat for the first 20-40%, then a cliff. | Michel et al., Fig. 3, p. 6 (stacked) |

All under 70 KB. Map notation: Xiong's x_l, W^1, W^2 are our x, W_1, W_2; Geva's K, V are our W_1^⊤, W_2.

## 14. Limits and open questions

- Kronecker rank describes the layer at fixed weights only.
- Yun is existence at exponential depth, norm-free; how much practical depth and width buy is open here.
- No proof that skips prevent collapse in trained transformers (Dong's open challenge).
- Why gating helps is unexplained by its author.
- Why post-LN beats pre-LN in shallow models has proposed explanations (Takase), no settled one.

**Check-yourself ideas (ours).** (1) Heads 1 and 2 learn the same A but different M: what is the layer's Kronecker rank? (1, since A⊗M_1 + A⊗M_2 = A⊗(M_1+M_2).) (2) A sequence of N copies of one token passes through an attention-only stack with positions removed: what can it compute? (3) A parallel block with zeroed MLP output weights: what is left? (4) A network X ← X + JX, J uniform: what happens to the relative and absolute differences between rows? (5) You want a gated MLP with the parameter count of a ReLU MLP of width 4d: derive d_ff.

## 15. Not opened or not verified

- Not opened: He et al.; Mnih and Hinton; Dauphin et al.; Chen et al. 2018, Baevski and Auli, Child et al., Wang et al. 2019 (pre-LN history, as cited by others); Wang and Komatsuzaki (GPT-J); Van Loan and Pitsianis; ViT Table 1 (86M), GPT-3 175B, Mistral config (all carried from old pages).
- Xiong's supplement (proofs, other-layer analysis) not read. Its BERT speed-up sentence is inconsistent (section 6).
- Yun: proofs of Lemma 6 categories 2-3 (pp. 18-19) and Theorem 3 (pp. 21-22) not read in full. The main text and appendix count quantisation layers slightly differently.
- Murphy pp. 557-561 (printed 527-531) read: block pseudocode uses post-LN, names both orders, and Table 15.1 compares self-attention O(N²d), recurrent O(Nd²), convolution O(kNd²). His CNN/RNN comparison was not otherwise needed.
- Elhage: read the overview, the attention-head, independence, induction and notation passages of the HTML (saved `library/papers/elhage21/`); no page numbers, cite by section.
- Michel pages 1-2 and Voita figures not viewed. Olsson pp. 1-2 only.
- Saved text: `library/text/{attention, yun-universal, prenorm, dong-rank, glu, rmsnorm, layernorm, ffnmemory, prunedheads, gpt2, pml-book, palm, llama1, vit22b, nguyen19, takase22, voita19, olsson22}.txt`.
