# Source pack: `vit` (Vision Transformer)

"Ours" marks a derivation, computation or counterexample made for this pack. None is claimed as new mathematics; the finisher should check it. Page numbers are PDF pages. Numbers tagged [check] come from `book/packs/vit-check.py` (NumPy, runs in seconds). Symbols follow `book/notation.md`: rows are tokens. Extra symbols here: H×W image, C channels, P patch side, K kernel side (not the keys matrix; say so once), x_n ∈ R^{P²C} a flattened patch, E ∈ R^{P²C×d} the patch matrix, E_pos the position table, L blocks.

## 0. Assignment

- `src/graph.ts`: tier 3, **full**, after `block`. Title "Vision Transformer". Question "How can a transformer classify an image?" Needs `block`, `embeddings`, `positions`. `clip`, `deit` and `dino` build on it.
- This page prepares the reader for CLIP's image tower. Name no course exercise. No full ViT block and no head reshape in code.
- Neighbours: `block` owns the encoder (use it as given: pre-LN, attention then MLP, permutation equivariance proved there, section 2 of that pack). `positions` owns the encodings. `embeddings` owns the patch projection as an input map. `convolution` owns the operation (the chapter file `book/chapters/convolution.mdx` does not exist yet, so restate the definition here). `deit` keeps the distillation token; this page covers DeiT's training recipe only. `clip` and `dino` own other training signals.

### The entry, corrected

**Essence** (kept).

**Question** (kept). What does a convolutional network know about images in advance, and what does it cost to learn that instead?

**Main result** (corrected). Cordonnier et al., Theorem 1: a multi-head self-attention layer with K² heads, relative position scores of dimension ≥ 3 and input **pixels** as tokens can express a K×K convolution with min(d_h, d_out) output channels. Six corrections:

1. **With K² heads the equality holds only in a limit.** Each head needs a one-hot attention row, which softmax reaches only as α → ∞. At finite scores, no choice of value and output matrices gives every K×K convolution on an image larger than the window (section 5.4, ours).
2. **The paper's finite-precision remark has an arithmetic error.** p. 6 says α = 46 suffices for float32 because the smallest positive float32 is about 10⁻⁴⁵. But e⁻⁴⁶ ≈ 1.05·10⁻²⁰, not 10⁻⁴⁵. Underflow to zero needs α above about 104 [check]. α = 46 is enough in the weaker sense that 1 + 10⁻²⁰ rounds to 1.
3. **One extra head removes the limit** if each head has a free position-score table (ours, section 5.4): K²+1 heads give the convolution exactly at finite scores. The paper's Lemma 3 gives the right span criterion but its proof builds a different mixing matrix per query pixel, although the value matrices cannot depend on the pixel. Do not quote Lemma 3 as an "if and only if".
4. **A patch version exists but is not a peer-reviewed publication.** [Li, Chen, He, Hsieh](https://arxiv.org/pdf/2111.01353) (arXiv, November 2021) prove it; the [OpenReview record](https://openreview.net/forum?id=W2gO9bYYG5P) shows the ICLR 2022 submission as **withdrawn** (seen through a search result, the page itself not opened). It needs relative position bias and head width d_h ≥ d, which ViT-B (d_h = 64, d = 768) does not have. I found no published theorem covering patches.
5. **Additive absolute positions suffice** given spare width (ours, section 5.6). This contradicts Li et al.'s remark that absolute encodings cannot produce the pattern (p. 4). It covers one attention layer without layer norm.
6. **The theorem does not predict the sample-size gap.** Expressivity says nothing about training. "The gap shrinks as data grows" is a heuristic that the experiments support. The entry's "this predicts" must become "this leaves training preference as the explanation, and the usual heuristic predicts". A statement that *is* provable: a ViT cannot tell apart images whose patches were permuted by a fixed permutation (section 6, ours).

Smaller: the entry's "Halving P gives 4 times the tokens and 16 times the attention scores" is right for the scores, but total arithmetic of ViT-B grows only about 4.5 times from P = 16 to P = 8, because the score and value products are 4% of the work at N = 197 (section 3) [check].

## 1. Introduction and history

### What to open with

The student has a transformer block over a table of tokens (`block`) and knows convolution as a local, shared filter. A block accepts any N×d table. An image is H×W×C numbers, so the only missing step is to choose the tokens. Pixels are the first idea and fail on cost: a 224×224 image has 50,176 pixels, so each head would hold about 2.5·10⁹ scores (ours). Then ask what the block knows about images once tokens are chosen: almost nothing.

**Core statement (suggested).** > **The Vision Transformer.** Cut the image into patches, embed each patch as a token and run an ordinary transformer encoder; what a convolution assumes about neighbourhoods and translation must then come from the data, the augmentation, a teacher or the design.

### Dated history

- **1989, 1998.** Convolutional networks with local receptive fields and weight sharing: LeCun et al., as described by [Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) §5.5.6, pp. 287-289.
- **November 2017.** [Wang et al., non-local networks](https://arxiv.org/pdf/1711.07971): an attention-like block, inspired by non-local means, inserted into CNNs for long-range dependence.
- **2018.** Parmar et al., Image Transformer: attention in local neighbourhoods of pixels (as summarised in ViT §2, p. 2; not opened).
- **April 2019.** [Bello et al.](https://arxiv.org/pdf/1904.09925) concatenate attention features with convolutional ones and gain 1.3% ImageNet top-1 over ResNet-50 (p. 1-2).
- **June 2019.** [Ramachandran et al.](https://arxiv.org/pdf/1906.05909) replace every spatial convolution of a ResNet with local self-attention and beat the baseline with 12% fewer FLOPs and 29% fewer parameters (abstract, p. 1).
- **November 2019.** [Cordonnier, Loukas, Jaggi](https://arxiv.org/pdf/1911.03584) (ICLR 2020): attention can express convolution; their CIFAR-10 models apply full attention after 2×2 invertible downsampling (p. 6).
- **October 2020.** [Dosovitskiy et al., ViT](https://arxiv.org/pdf/2010.11929) (ICLR 2021): a plain encoder on 16×16 patches, pre-trained at scale. The authors name Cordonnier's 2×2-patch model as "most similar to ours" (p. 2). So ViT did **not** invent patches as tokens or full attention on them; its contribution is that at scale the plain model matches or beats strong CNNs. iGPT (Chen et al. 2020, attention on pixels, 72% linear ImageNet) is cited there too (p. 2).
- **December 2020.** [DeiT](https://arxiv.org/pdf/2012.12877) (Touvron et al., ICML 2021): 83.1% with ImageNet-1k only.
- **March 2021.** [Swin](https://arxiv.org/pdf/2103.14030) (hierarchy and windows); [ConViT](https://arxiv.org/pdf/2103.10697) (soft convolutional initialisation).
- **June 2021.** [Steiner et al.](https://arxiv.org/pdf/2106.10270) (TMLR 2022) on augmentation and regularisation; [Xiao et al.](https://arxiv.org/pdf/2106.14881) on convolutional stems; [Chen et al.](https://arxiv.org/pdf/2106.01548) on sharpness-aware training.
- **November 2021.** [He et al., MAE](https://arxiv.org/pdf/2111.06377): self-supervised ViT-H reaches 87.8% with ImageNet-1k only (p. 1). Li et al.'s patch theorem.
- **January 2022.** [ConvNeXt](https://arxiv.org/pdf/2201.03545). **October 2023.** [Smith et al., ConvNets match ViTs at scale](https://arxiv.org/pdf/2310.16764).

**Questions the chapter answers.** How is an image made into tokens, and what does the choice of P cost? What does the model output? Can attention do what convolution does? Why then did ViT need so much data? What else supplies the missing assumptions? When is a ConvNet still the right choice?

## 2. Locality and weight sharing

**Definition (same-size convolution, stride 1; this is cross-correlation, as in deep learning libraries).** For X ∈ R^{H×W×C}, a kernel W ∈ R^{K×K×C×D} with K odd, r = (K−1)/2 and zero padding,

(X ⋆ W)_q = Σ_{δ ∈ Δ_K} X_{q+δ} W_δ, Δ_K = {−r,…,r}², W_δ ∈ R^{C×D}, X_{q+δ} a 1×C row.

Cordonnier eq. 5 (p. 3) is this with a bias. Padding, stride and dilation remarks: p. 4. **Stride-1 padding matters for the proof:** an attention row always sums to one over existing tokens, so an offset that leaves the image cannot return zero; pad by r zeros and read only the original positions (p. 4).

**Three assumptions** (Bishop pp. 287-289; [Murphy](https://probml.github.io/pml-book/book1.html) §15.5.6, p. 562 and ch. 14): local receptive fields, the same weights at every position, and subsampling. Murphy p. 562 names them locality, equivariance (weight tying) and invariance (pooling). Count (ours): a 3×3 layer with C = D = 768 has 9·768² = 5.3 million weights at any image size; a dense layer from a 14×14×768 grid to the same grid has (196·768)² ≈ 2.3·10¹⁰.

**Definition.** (T_s X)_q = X_{q−s} on the periodic grid Z_H × Z_W. A map F is *translation equivariant* if F(T_s X) = T_s F(X), *invariant* if F(T_s X) = F(X).

**Proposition (standard).** A linear map F between functions on a periodic grid is translation equivariant iff it is a circular convolution. *Proof.* (⇐) F(X)_q = Σ_δ X_{q+δ}W_δ gives F(T_sX)_q = Σ_δ X_{q+δ−s}W_δ = F(X)_{q−s}. (⇒) Linearity gives F(X)_q = Σ_k X_k M_{k,q}. Equivariance applied to all X gives M_{k,q} = M_{k+s,q+s}, so M_{k,q} depends only on k − q; call it W_{k−q}. ∎ The statement says nothing about locality: that is the separate condition W_δ = 0 outside a window. On a finite image with zero padding, equivariance holds only away from the border.

**Where ViT stands (ours).** On a periodic grid: (a) attention whose scores depend on contents and on the offset k − q is translation equivariant, since shifting the image shifts queries, keys and offsets together; with content-free scores it is a convolution with kernel softmax over offsets. (b) Attention with no position information is permutation equivariant (`block`). (c) The patch projection commutes only with shifts by multiples of P. (d) An absolute position table breaks translation equivariance. So the loss of equivariance in ViT comes from the patch grid and the absolute table, not from attention as such.

The ViT paper's own wording (p. 4, "Inductive bias"): locality, two-dimensional neighbourhood structure and translation equivariance are in every CNN layer; in ViT only the MLP is local and equivariant, self-attention is global, 2-D structure enters only through patch cutting and position interpolation, and at initialisation the position table carries no 2-D information. (The paper calls the MLP "local and translationally equivariant" in the sense that it acts on each token separately with shared weights.)

## 3. Patches as tokens

Cut into non-overlapping P×P patches: N = HW/P² tokens, each x_n ∈ R^{P²C}, embedded as x_n E (ViT eq. 1, p. 4). One matrix applied to every patch is a convolution with kernel P and stride P (Xiao et al. p. 1-2 state this).

| image | P | N | (N+1)² scores per head |
|---|---|---|---|
| 224 | 32 | 49 | 2,500 |
| 224 | 16 | 196 | 38,809 |
| 224 | 8 | 784 | 616,225 |
| 384 | 16 | 576 | 332,929 |

For 16×16 RGB patches, P²C = 768, equal to ViT-B's d. So E is square and *can* be invertible, losing nothing. For P = 32, P²C = 3,072 > 768, so E must discard directions.

**Cost (ours, with the block count of the `block` pack).** Per image ViT-B needs about L(12Nd² + 2N²d) multiplications with N+1 rows: 4Nd² projections, 2N²d scores and values, 8Nd² MLP. The quadratic part passes the linear part only when N > 6d = 4,608. [check]:

| side, P | total | 2N²d part |
|---|---|---|
| 224, 32 | 4.3·10⁹ | 1% |
| 224, 16 | 17.4·10⁹ | 4% |
| 224, 8 | 78.0·10⁹ | 15% |
| 384, 16 | 55.1·10⁹ | 11% |

These agree with DeiT-B's published 17.6 and 55.4 GFLOPs (Swin Table 1, p. 6). The ViT paper also notes the quartic growth in image side "only barely starts happening" at large sizes on TPU timings (p. 19). Memory of the score tables, h(N+1)² numbers, does grow quadratically in N.

**When to choose P.** Smaller P means more tokens, not more parameters in the blocks. ViT: shrinking P gives "surprisingly robust improvements" (app. D.2, p. 16). Steiner §4.6, p. 8: at equal throughput, prefer a larger model with patch 32 to a thinner model with patch 16.

## 4. The Vision Transformer

ViT §3.1, pp. 3-4, eqs. 1-4, in rows:

- z_0 = [x_cls ; x_1E ; … ; x_NE] + E_pos ∈ R^{(N+1)×d}, E_pos ∈ R^{(N+1)×d} learned
- z'_ℓ = MSA(LN(z_{ℓ−1})) + z_{ℓ−1}; z_ℓ = MLP(LN(z'_ℓ)) + z'_ℓ (GELU, two layers)
- y = LN(z_L^0), the class row. Head: one-hidden-layer MLP in pre-training, one linear layer in fine-tuning (p. 3); the fine-tuning head is zero-initialised (p. 4).

**Variants (Table 1, p. 5).** B: L=12, d=768, MLP 3072, h=12, 86M. L: 24, 1024, 4096, 16, 307M. H: 32, 1280, 5120, 16, 632M. Name B/16 = variant and patch side.

**Parameter count (ours, keep from the old page).** Embedding (P²C+1)d, class row d, positions (N+1)d; per block 4d²+4d (attention with biases), 2d·d_mlp + d + d_mlp (MLP), 4d (two norms); final norm 2d; head (d+1)c. ViT-B/16 with 1000 classes: **86,567,656**; B/32: 88,224,232 [check]. The estimate 12·L·d² = 84.9M from `block`. Exact counts for L/16 (304,326,632) and H/14 (632,045,800) from the same formula; the paper prints 307M and 632M.

**Class token or pooling.** The class token is copied from BERT (p. 3). Appendix D.3 and Figure 9 (p. 17): global average pooling works about as well, *but needs a different learning rate*; with the wrong rate it looks much worse. Steiner drops the MLP head's hidden layer (p. 4). DeiT uses a linear head throughout (p. 8).

**Worked example: a query as a readout (ours, keep).** Class query scores a gull patch 2 and two sky patches 0: weight e²/(e²+2) = 0.787 on the gull, against 1/3 for average pooling [check]. With two gulls and one sky: 0.468 per gull (the revision prompt). Caveat for the text: after L blocks the patch rows are already mixed, so average pooling does not average raw patches.

**CLIP's image tower** ([Radford et al.](https://arxiv.org/pdf/2103.00020) §2.4, p. 5): ViT with one extra layer norm on the combined patch and position embeddings before the encoder, and a slightly different initialisation. CLIP then uses a linear projection of the image feature into the shared space (p. 4).

**Hybrid input** (p. 4): the tokens can be cells of a CNN feature map.

## 5. Attention can express convolution

This is the main result. Order: pattern lemma, quadratic encoding, theorem with limit, error bound, exactness, patches.

### 5.1 Setting

Tokens are pixels, rows x_k ∈ R^{1×C}. Head m: attention matrix A^{(m)} (rows sum to 1), values W_V^m ∈ R^{C×d_h}, output block W_O^m ∈ R^{d_h×D}. Layer output (strips lemma of `block`): out = Σ_m A^{(m)} X W_V^m W_O^m. Write M_m = W_V^m W_O^m ∈ R^{C×D}. No residual, norm, MLP or activation; the claim is about one attention layer (Cordonnier §2.1, p. 2).

**Relative position scores** (Transformer-XL form, Cordonnier eq. 8, p. 3): score(q,k) = q_q^⊤k_k + q_q^⊤ Ŵ r_δ + u^⊤W_K x_k + v^⊤ Ŵ r_δ, δ = k − q, with u, v per head and r_δ shared. Set W_Q = W_K = 0 and Ŵ = I: score = v^⊤r_δ, independent of content.

### 5.2 Lemma 1 and Lemma 2

**Lemma 1 (Cordonnier p. 4; sign made consistent, ours).** Let h = K² heads map one-to-one to offsets δ_m ∈ Δ_K, d_h ≥ D, and suppose A^{(m)}_{qk} = 1 if k = q + δ_m, else 0. Then for every kernel W there are value and output matrices with out = X ⋆ W at all q whose window lies in the (padded) image. *Proof.* (A^{(m)}X)_q = x_{q+δ_m}. Since d_h ≥ D, choose M_m = W_{δ_m} (for example W_V = [W_{δ_m} 0], W_O = [I_D; 0]). Sum over m. ∎

The paper's Lemma 1 writes the condition with f(h) = q − k and Lemma 2 with k − q = Δ. Harmless (re-label the heads), but use one sign.

**Head width (ours, sharpening).** The only requirement is that W_V^m W_O^m can equal any C×D matrix, so d_h ≥ min(C, D) suffices. The paper states min(d_h, D) output channels and, for d_h < D, that any d_h of the outputs can be matched (p. 5). Its sentence that W^{(h)} "can be seen to be of rank D_out − D_h" means rank at most d_h.

**Lemma 2 (p. 5-6).** With r_δ = (‖δ‖², δ_1, δ_2) and v = −α(1, −2Δ_1, −2Δ_2), lim_{α→∞} softmax(score_q)_k = 1 if k − q = Δ and 0 otherwise. *Proof.* v^⊤r_δ = −α(‖δ‖² − 2⟨Δ,δ⟩) = −α‖δ−Δ‖² + α‖Δ‖². The last term does not depend on k and cancels in the softmax. So A_{qk} = e^{−α‖δ−Δ‖²} / Σ_{k'} e^{−α‖δ'−Δ‖²}. If q + Δ is a token, its term is 1 and all others are at most e^{−α}. ∎ (If q + Δ is outside the grid, the weight concentrates on the nearest tokens, not on zero; hence the padding.) r_δ has dimension 3, so D_p = 3 ≤ d_k is enough.

### 5.3 The theorem and its error bound

**Theorem (Cordonnier Theorem 1, p. 3; stated with its real conditions, ours).** Pixel tokens, zero padding by r, K² heads, d_h ≥ min(C,D), relative scores of dimension ≥ 3. For every kernel W and every ε > 0 there are **finite** parameters with max_q ‖out_q − (X⋆W)_q‖_∞ ≤ ε for all inputs with entries bounded by B; exact equality is the limit α → ∞.

*Error bound (ours).* Let t = q + δ_m and η = 1 − A_{qt}. Off-target terms sum to at most Σ_{n∈Z², n≠0} e^{−α‖n‖²} = θ² − 1, θ = Σ_{n∈Z} e^{−αn²}, so η ≤ 1 − θ^{−2} ≈ 4e^{−α}, **independent of image size**. Then (A^{(m)}X)_q − x_t = η(x̄ − x_t), x̄ an average of the other rows, of size at most 2ηB per entry. So the output error is at most 2ηB · max_j Σ_{δ,i} |W_{δ,i,j}|. ∎ (Note the paper's two displayed limit formulas on p. 6 are garbled typographically; derive as above.)

### 5.4 Can it be exact?

The paper's handling: Theorem 1 says "can express"; Lemma 1 assumes a one-hot softmax; Lemma 2 proves it only as a limit; a closing remark (p. 6) argues that finite precision makes a finite α enough, with the wrong constant (correction 2 above). Appendix D, Lemma 3 (pp. 15-16) replaces one-hot rows by a span condition and says the theorem follows from Lemma 2, which again holds only in the limit. Li et al.'s patch proof (Lemma 2, p. 12) does the same: a bias M on one offset, M → ∞, "M = 40 … up to machine precision". So read "express" as "is in the closure of".

**Proposition A (ours): K² heads with finite scores are not enough.** Suppose scores are finite and content-free and the image has a position outside the window of q. Then the layer cannot realise every K×K convolution when CD ≥ K². *Proof.* out_q = Σ_k x_k (Σ_m A^{(m)}_{qk} M_m). Equality with the convolution for all X needs Σ_m A^{(m)}_{qk}M_m = W_{k−q} (zero outside the window). Choose the K² matrices W_δ linearly independent. They lie in the span of M_1,…,M_{K²}, so the M_m are linearly independent. Then for k outside the window Σ_m A^{(m)}_{qk}M_m = 0 forces A^{(m)}_{qk} = 0, but softmax is strictly positive. ∎ [check]: at α = 2 the nine indicator vectors are not in the row space of the nine attention rows. (Kernels with structure, such as one input and one output channel, can need fewer heads and are not covered.)

**Proposition B (ours): K²+1 heads are enough.** Let head m ≥ 1 have position score log 2 at offset δ_m and 0 elsewhere, and head 0 score 0 everywhere. On n tokens, for q + δ_m inside the image, A^{(m)}_q = (1 + e_{q+δ_m})/(n+1) and A^{(0)}_q = 1/n·1. Hence e_{q+δ_m} = (n+1)A^{(m)}_q − n A^{(0)}_q. So set M_m = (n+1)W_{δ_m} and M_0 = −n Σ_δ W_δ. Then out = X⋆W exactly, with finite parameters that do not depend on q. ∎ [check]: ten heads on the 6×6 padded example reproduce the Sobel output to rounding error.

Price, to state: it needs a free score per offset (learned bias table, as in Li or Swin; the quadratic encoding cannot produce it), weights grow with n and depend on the image size, and the output is a difference of large nearly equal terms, so it is numerically poor. It shows that exactness is a matter of head count, not of softmax as such.

### 5.5 Worked example: a 3×3 convolution as nine heads [check]

X (4×4, one channel) rows: (1,2,0,1), (0,3,1,2), (2,1,4,0), (1,0,2,3). Kernel (vertical Sobel, cross-correlation order) rows (1,0,−1), (2,0,−2), (1,0,−1). Zero-pad to 6×6 (36 tokens). Head (a,b), a,b ∈ {−1,0,1}, has A_{qk} ∝ exp(−α‖k−q−(a,b)‖²) and scalar value weight W_{a,b}. Sum the nine heads and read the inner 4×4.

Exact output rows: (−7,1,3,1), (−9,−3,4,6), (−5,−6,0,11), (−1,−4,−5,8).

| α | weight on target (interior) | max error | bound of 5.3 (2η·Σ|W|·max|X|) |
|---|---|---|---|
| 1 | 0.318 | 5.18 | 43.6 |
| 2 | 0.619 | 2.56 | 24.4 |
| 4 | 0.931 | 0.438 | 4.44 |
| 8 | 0.99866 | 0.0084 | 0.086 |
| 16 | 0.9999995 | 2.8·10⁻⁶ | 2.9·10⁻⁵ |

At α = 4 the output rows are (−6.72, 0.83, 2.91, 1.15), (−8.68, −2.97, 3.83, 5.94), (−5.01, −5.79, 0.07, 10.56), (−1.16, −3.95, −4.63, 7.68). For one query (image pixel (1,1)) and head (0,+1): at α = 1 weight 0.318 on the target and 0.117 on each of its four neighbours; at α = 4, 0.931 and 0.017. Say what it shows: convergence like e^{−α}, and no finite α gives the integers.

A chapter figure could draw the nine attention peaks around one query; no interactive figure is needed.

### 5.6 Patches

**Statement (Li et al., Theorem 1, p. 3).** Patch tokens, relative position bias, d_h ≥ d, d_O ≥ P²D: a layer with (2⌈(K−1)/(2P)⌉+1)² heads can express any K×K convolution with D output channels. For K < 2P that is **9 heads** (Corollary 4). Here d is the token width and their proof takes W_V = I, so the tokens must be, in effect, the raw flattened patches (their experiments fix the patch projection to the identity, p. 14).

**Why 9.** An output pixel near a patch edge reads pixels of neighbouring patches; when r ≤ P, all of them lie in the 3×3 block of patches around it. Head m copies the whole neighbour patch at offset δ_m, and one output matrix picks out, for each output pixel, the K² input pixels it needs. The head indexes a *patch* offset, not a pixel offset, so the count does not grow with K. Contrast 25 heads for a 5×5 kernel on pixels. Li's Theorem 5/6 (pp. 5-6, 13-14) give matching lower bounds (K² for pixels, 9 for patches) for some kernel; their proofs assume content-free attention weights without saying so.

**Proof with head widths (ours).** Let E be injective, so E has a right inverse E⁺ ∈ R^{d×P²C} with E E⁺ = I. The convolution on patch p is y_p = Σ_{δ∈{−1,0,1}²} x_{p+δ} M_δ, with M_δ ∈ R^{P²C×P²D} collecting the kernel weights from pixels of the patch at offset δ to output pixels of patch p (the same for all p, by weight sharing). Give head m the one-hot pattern at patch offset δ (Lemma 2, in the limit) and W_V^m W_O^m = E⁺ M_δ. Then Σ_m A^{(m)} (xE) E⁺M_{δ_m} = y. The product W_V W_O has rank ≤ d_h, so one head needs d_h ≥ rank M_δ, far less than d for most offsets; a block of larger rank can be split over ⌈rank M_δ / d_h⌉ heads with the same pattern. [check], generic 3×3 kernel, P = 16, C = 3:

| D | rank centre | rank edge (4) | rank corner (4) | heads of width 64 |
|---|---|---|---|---|
| 1 | 256 | 16 | 1 | 4 + 4 + 4 = 12 |
| 3 | 768 | 48 | 3 | 12 + 4 + 4 = 20 |

So ViT-B's 12 heads of width 64 can realise a one-channel 3×3 convolution this way, and not a three-channel one by this construction (this is a sufficient condition; content-dependent attention is not analysed).

**With ViT's own additive absolute positions (ours).** Let d ≥ P²C + 4. Let E write the patch into the first P²C coordinates and let the position table write (i, j, i²+j², 1) into four others, zero elsewhere (a legal choice of E and E_pos). Then W_Q and W_K can read only the position coordinates, and W_V only the content coordinates (E⁺ is zero on the rest). Take key = (k_i, k_j, ‖k‖²) and query = (2α(q_i+a), 2α(q_j+b), −α), which is linear in (q_i, q_j, 1). Then score = −α‖k − q − (a,b)‖² + α‖q+(a,b)‖²; the second term is constant in k. So the nine shifts exist, and the construction above goes through. [check] verifies equality for P = 4, C = 3, D = 2 on a 3×3 patch grid to 2·10⁻¹⁴.

**Conditions this needs, to state plainly:** spare width (ViT-B/16 has d = 768 = P²C, so **not** B/16; L/16 with d = 1024 qualifies), heads wide enough or numerous enough for rank M_δ, one ring of zero patches as padding, no class row in the attended set (or a position code that makes its weight vanish), and **no layer norm before the attention**. ViT normalises each token first, which rescales content and position codes together by a token-dependent factor; none of these constructions covers a real ViT block. That is an open gap, not proved impossible.

**What the theorem does not say.** It is existence of weights. Not that gradient training finds them, not that ViT is "more powerful" in a sample sense, and nothing about stacked layers with nonlinearities.

**Evidence that training finds something like it.** Cordonnier §4: on CIFAR-10, six layers, 9 heads, 2×2 downsampled input. With quadratic scores heads move to a grid around the query (Fig. 3, p. 7); test accuracy 93.8% vs ResNet18 93.8%, at 12.1M vs 11.2M parameters and **6.2B vs 1.1B** FLOPs (Table 1, p. 7). Learned relative embeddings: 91.8%. Learned plus content attention: 87.1%, 29.5M, 15B; some heads in layers 2-3 still attend at fixed shifts (p. 8). So the match is partial once content attention is present. ViT §4.5 (p. 8): on patches, some heads are local already in low layers, others attend to most of the image.

## 6. Inductive bias and sample size

**The heuristic.** Test error splits into what the class cannot express and what finite data fail to determine. A larger set of functions compatible with the data, without a preference for local shared filters, needs more data to single one out; as data grow the preference matters less. This is an argument about *training algorithm plus architecture*, not expressivity.

**What can be proved about ViT (ours; the technique is Ng 2004 and Li et al. 2021).** Let Π_N permute the patch rows (class row fixed) and Π_in permute the P²C coordinates inside every patch, both fixed once. Then Φ(Π_N x Π_in; E_θ', E_pos', rest) = Φ(x; θ) with E' = Π_in^⊤E and E_pos' = Π_N E_pos, because the blocks are permutation equivariant (`block` pack, section 2) and the class row (or the mean) is read out. With iid initialisation of the entries of E and E_pos, θ' has the same distribution as θ, and gradient descent, momentum, weight decay and Adam steps commute with this relabelling. By induction, **training on permuted images and testing on equally permuted images gives the same distribution of predictions as training on the originals.** ∎ So a ViT has no built-in knowledge of which patches are adjacent or which pixel of a patch is where; the only image structure it is given is which pixels share a patch. A CNN does not have this property. Conditions: iid initialisation, permutation applied after augmentation, no hybrid stem, no 2-D interpolation step.

**Theory source for a provable gap.** [Li, Zhang, Arora](https://arxiv.org/pdf/2010.08515) (ICLR 2021), abstract and pp. 1-2: there is a distribution on R^d × {±1} on which any orthogonal-invariant algorithm (fully connected nets with most gradient methods from Gaussian initialisation) needs Ω(d²) samples while O(1) suffice for convolutional architectures; variants for Adam (permutation equivariance). This is about **fully connected nets vs CNNs, not ViT**. Cite it as evidence that invariance of the training algorithm can cost samples; make no rate claim for ViT.

**ViT's data experiments.** (§4.3, pp. 6-7.)

*Experiment 1: ImageNet, ImageNet-21k, JFT-300M* (Fig. 3; Table 5, p. 15; fine-tuned at 384):

| pre-training | B/16 | B/32 | L/16 | L/32 | H/14 |
|---|---|---|---|---|---|
| ImageNet (1.3M) | 77.91 | 73.38 | 76.53 | 71.16 | - |
| ImageNet-21k (14M) | 83.97 | 81.28 | 85.15 | 80.99 | 85.13 |
| JFT-300M | 84.15 | 80.73 | 87.12 | 84.37 | 88.04 |

On ImageNet alone the larger L models are **worse** than B. Confounds: the datasets differ in labels, number of classes and schedule (Table 3, p. 13: 300 epochs with dropout 0.1 and weight decay 0.3 on ImageNet, 90 or 30 on 21k, 7 or 14 on JFT), and regularisation was tuned on the smaller ones. BiT ResNets span the shaded band and lead on ImageNet alone.

*Experiment 2: subsets of JFT* (9M, 30M, 90M, 300M), same hyper-parameters, early stopping, **5-shot linear accuracy** (not fine-tuning). The cleaner test. Read from Fig. 4 by eye [approximate]: at 9M, ResNet152x2 ≈ 53% vs ViT-L/16 ≈ 42%; at 300M, ViT-L/16 ≈ 72% vs ≈ 69%. ViT-B/32 is much worse than ResNet50 at 9M and better from 90M. JFT is private (the paper calls it in-house, p. 2), so this cannot be repeated outside Google.

**A public version of the same prediction.** ConViT Table 2, p. 6: DeiT-S vs ConViT-S (same recipe, ConViT initialised near convolution) on class-balanced fractions of ImageNet-1k:

| fraction | 5% | 10% | 30% | 50% | 100% |
|---|---|---|---|---|---|
| DeiT-S top-1 | 34.8 | 48.0 | 66.1 | 74.6 | 79.9 |
| ConViT-S top-1 | 47.8 | 59.6 | 73.7 | 78.2 | 81.4 |
| relative gain | 37% | 24% | 12% | 5% | 2% |

The gap shrinks monotonically. Caveats: ConViT also differs in gating and size slightly, and the other sentence on p. 6-7 quotes 59.5 vs 46.5 at 10%, not matching the table.

**Scale study** (§4.4, Fig. 5, p. 7-8; Table 6, p. 15): with JFT pre-training, ViT needs about 2-4× less compute than BiT ResNets for the same transfer average; hybrids win at small compute, the advantage vanishes for large models. Headline: H/14 88.55% on ImageNet vs BiT-L 87.54 and Noisy Student 88.4/88.5; pre-training 2.5k TPUv3-core-days vs 9.9k and 12.3k (Table 2, p. 6). The authors caution that schedule and optimiser differ (p. 6).

## 7. Replacing data by augmentation, regularisation and other means

### DeiT's recipe

Same architecture as ViT-B (d = 768, h = 12, 86M; Table 1, p. 9), ImageNet-1k only. **81.8%** at 224, **83.1%** fine-tuned at 384 (Table 8, p. 15), against ViT-B/16's 77.91 (at 384). Cost: 53 hours pre-training on one 8-GPU node, optionally 20 more for fine-tuning (p. 2). Recipe (Table 9, p. 16) next to ViT's:

| | ViT-B | DeiT-B |
|---|---|---|
| epochs, batch | 300, 4096 | 300, 1024 |
| optimiser, peak lr | AdamW, 0.003 | AdamW, 0.0005·batch/512 |
| weight decay | 0.3 | 0.05 |
| warmup epochs | 3.4 | 5 |
| label smoothing | no | 0.1 |
| dropout | 0.1 | no |
| stochastic depth | no | 0.1 |
| repeated augmentation | no | yes |
| gradient clipping | yes | no |
| RandAugment, Mixup, CutMix, erasing | no | 9/0.5, 0.8, 1.0, 0.25 |

**Ablation** (Table 8, p. 15; DeiT-B at 224, remove one ingredient): none removed 81.8 ± 0.2; SGD pre-training 74.5; no RandAugment 79.6; AutoAugment instead 81.2; no Mixup 78.7; no CutMix 80.0; neither 75.8; no repeated augmentation 76.5; with dropout 81.3; with weight averaging 81.9; **no random erasing 4.3, no stochastic depth 3.4** (marked as not training well, "possibly because hyper-parameters are not adapted"). The last two show fragility, not that these ingredients are worth 78 points.

Definitions for one line each: Mixup blends two images and their labels; CutMix pastes a rectangle and mixes labels by area; stochastic depth drops whole residual branches at random; repeated augmentation puts several augmented copies of an image in a batch.

Distillation (Table 3, p. 10): a hard-label convnet teacher raises DeiT-B to 83.4 (224) and 84.5 (384); 85.2 at best (p. 9). Details belong to `deit`; one sentence and `<Link id="deit" />`.

### Steiner et al.

Claim (abstract, p. 1; Fig. 1, p. 2): well-chosen augmentation and regularisation ("AugReg") are worth roughly a tenfold increase in data; ImageNet-21k models match or beat the JFT-300M numbers. Table 3, p. 9, ImageNet top-1 at 384 after fine-tuning:

| model | 1k, 300 ep | 21k, 30 ep | 21k, 300 ep | JFT-300M (from ViT paper) |
|---|---|---|---|---|
| B/16 | 81.63 | 83.46 | 85.49 | 84.15 |
| B/32 | 76.60 | 78.65 | 83.59 | 80.73 |
| L/16 | 77.21 | 84.48 | 85.59 | 87.12 |

(Column i21k^v2 selects the 300-epoch checkpoint by ImageNetV2 instead and gives B/16 86.15, B/32 83.59, L/16 87.08.) Caveats, all needed: JFT models were trained without this AugReg, for 7-14 epochs, so this is not a like-for-like data comparison; "regardless of whether … more data or better AugRegs, one has to spend roughly the same amount of compute" (p. 2); on 21k with the schedule fixed at 30 epochs, AugReg **hurts** all but the largest models, and helps again at 300 epochs (p. 7); augmentation helps more often than regularisation (§4.4, p. 7); L/16 on ImageNet-1k alone stays below B/16. For small downstream sets, fine-tune a pre-trained model: training from scratch on 3k images did not reach transfer accuracy at any compute (§4.2, p. 6).

So the claim "ViT needs hundreds of millions of images" is too strong; the claim that survives is "with the original recipe it did, and a recipe can be traded for data at equal compute".

### Other substitutes

- **Optimiser.** [Chen, Hsieh, Gong](https://arxiv.org/pdf/2106.01548) (pp. 3, 5): from scratch on ImageNet with only Inception-style preprocessing, ViT-B/16 74.6% → 79.9% with sharpness-aware minimisation (which seeks weights whose neighbourhood all has low loss); ResNet-152 78.5 → 79.3. Cost: two gradient evaluations per step (standard for SAM; not re-read).
- **Self-supervision.** ViT's own masked patches: 79.9% for B/16, 4% below supervised pre-training (p. 9). MAE: ViT-H 87.8% with ImageNet-1k only (p. 1; at 448 px, resolution not re-checked).
- **Initialisation.** ConViT: gated positional attention initialised as convolution, free to leave it (pp. 3-5, Fig. 3). Li's two-phase training: CIFAR-100, CMHSA-5 78.74% vs DeiT-base 69.98% and ViT-base 60.90% (Table 1, p. 8); single run setting, withdrawn submission, and baselines at a different depth.

| substitute | what it supplies | choose it when | cost |
|---|---|---|---|
| larger pre-training set, then fine-tune | evidence | a pre-trained model exists; almost always for small tasks (Steiner §4.2) | free to the user, large to the producer |
| augmentation and regularisation | known invariances of labels | from scratch at ImageNet scale | longer schedules, sensitive hyper-parameters |
| teacher | another model's bias | a good cheap teacher exists (`deit`) | teacher forward pass per step |
| SAM | preference for flat minima | little augmentation | about 2× per step |
| convolutional stem or init | locality | optimisation is unstable or data are scarce | less "plain" architecture |

## 8. Position and resolution

**What is learned.** ViT uses a 1-D learned table; the model discovers 2-D structure: nearby patches have similar vectors, with row and column pattern (§4.5, p. 8; Fig. 7 centre, p. 9). Ablation (Table 8, p. 17; B/16, 5-shot linear): no position 0.614, 1-D 0.642, 2-D 0.640, relative 0.640. So the presence of position matters and the form barely does, *at 14×14 patches*; the authors speculate it is because the grid is small (p. 18). Without positions the class output is invariant to patch order (`block` proposition).

**Where relative scores help.** Swin Table 4, p. 8 (Swin-T ImageNet top-1): no position 80.1, absolute 80.5, absolute+relative 81.3, relative 81.3. A different architecture (7×7 windows) from ViT.

**New resolution.** Keep P, so N changes; E and the blocks apply unchanged; the table does not. ViT §3.2, p. 4: reshape the patch rows to the old grid, interpolate in 2-D to the new one, keep the class row. 224→384 at P = 16: 14×14 → 24×24, rows 197 → 577, scores per head ×8.58. DeiT p. 17: use **bicubic**, because bilinear averaging shrinks vector norms and the drop is large without fine-tuning. Then fine-tune; ViT fine-tunes at higher resolution "often beneficial" (p. 4). Swin similarly bicubic-interpolates its bias table (p. 5).

Checks for an implementation (old page, keep in words): the row count is a square plus one; permuting patches *after* positions are added leaves the class output unchanged, before, changes it.

## 9. Hierarchical and hybrid variants

**Swin** (§3, pp. 3-5). Start from 4×4 patches, merge neighbouring patches between stages (feature maps of several resolutions, as detection and segmentation need), attend inside M×M windows (M = 7), and shift the window partition by half a window on alternate layers so information crosses borders (Fig. 2, p. 2). Costs (eqs. 1-2, p. 4; C is their width): global MSA 4hwC² + 2(hw)²C, windowed 4hwC² + 2M²hwC, linear in the number of tokens hw. Relative position bias per head. Results (Table 1, p. 6): Swin-T 81.3 at 4.5G vs DeiT-S 79.8 at 4.6G; Swin-B 83.3 vs DeiT-B 81.8. Without shifting 80.2 (Table 4, p. 8). *Use it* for dense prediction or large images; a plain ViT stays simpler and is what CLIP-style towers above use.

**Convolutional stem** (Xiao et al.). Replace the single stride-16 patch convolution by a few stride-2 3×3 convolutions (and one fewer block to match FLOPs). Result: ~1-2% better ImageNet top-1, much less sensitivity to learning rate, weight decay, schedule and SGD vs AdamW (pp. 1, 9); they report the plain ViT losing ~7% with SGD (citing DeiT, p. 5). Pre-training on ImageNet-21k helps the plain ViT more than CNNs, narrowing the gap (p. 9).

**ConvNeXt.** Start from ResNet-50 and change one design choice at a time toward Swin (pp. 3-6): training recipe alone 76.1 → 78.8; then stage ratio, a 4×4 patchify stem, depthwise convolution, inverted bottleneck, 7×7 kernels, GELU, fewer activations and norms, layer norm, separate downsampling: 82.0 (p. 6) vs Swin-T 81.3. ImageNet-22k pre-trained XL reaches 87.8 (p. 7). Without hierarchy, "isotropic" ConvNeXt-B 82.0 vs ViT-B 81.8 (Table 2, p. 8). Lesson: much of the reported transformer advantage was recipe and macro design.

| design | token mixing | position of structure | choose when |
|---|---|---|---|
| ViT | global, all patches | patch cut, learned table | large pre-training, shared backbone with text models |
| DeiT recipe on ViT | same | plus augmentation, teacher | ImageNet-scale only |
| conv stem + ViT | global after local stem | early convolutions | unstable optimisation |
| Swin | shifted windows, pyramid | windows, relative bias | detection, segmentation, high resolution |
| ConvNeXt | 7×7 depthwise, pyramid | convolution | a ConvNet is preferred and accuracy must match |

The "choose when" column is our summary of the cited results, not a source's rule.

## 10. Evidence at equal compute, and limits

[Smith, Brock, Berrada, De](https://arxiv.org/pdf/2310.16764) (2023): NFNets (normaliser-free ConvNets) pre-trained on JFT-4B at 0.4k-110k TPU-v4 core hours follow a log-log loss-compute law; fine-tuned on ImageNet, the largest reaches 90.3% (90.4% with repeated augmentation) at about 110k hours, against reported ViT-g/14 90.2% (about 120k hours, their estimate) (pp. 1-3). "No strong evidence … that pre-trained ViTs outperform pre-trained ConvNets when evaluated fairly" (p. 4). Limits of that comparison, to state: ViT numbers are taken from other papers, fine-tuning recipes differ (SAM, repeated augmentation), compute is estimated, JFT is private.

The ViT paper's 2-4× advantage was against BiT ResNets, an older ConvNet; ConvNeXt and NFNet are stronger baselines.

**What the results do not support:** "attention sees globally, so it is better". No experiment isolates globality; local-window Swin beats global DeiT, and local heads appear in ViT itself.

**Open questions.** A patch expressivity theorem that includes layer norm and the class token. Whether gradient training reaches the convolutional construction from random initialisation in ViT-B (not shown). A sample-complexity separation for attention, not only for fully connected nets. Why augmentation and data are interchangeable only at matched compute.

**Common mistakes to avoid in the chapter.** "ViT has no locality" (patch projection and MLP are token-local). "ViT needs 300M images" (see section 7). "Theorem 1 is about ViT" (pixels, relative scores). "K² heads express convolution exactly" (limit). "ViT first used patches" (Cordonnier). "Self-attention is permutation invariant" (equivariant; the class readout is invariant).

## 11. Appendix material

- **A. Proof details:** error bound (5.3), Propositions A and B, patch rank table, the absolute-position construction.
- **B. Resizing arithmetic** (section 3 tables, interpolation). Ours: bilinear midpoint of two orthogonal unit vectors has norm 0.707.
- **C. Attention maps:** ViT Fig. 6 and 7 right (attention distance grows with depth, some low-layer heads already global, p. 8-9), Fig. 11 p. 18 (hybrids show less early localised attention). Maps show weights, not what the model uses.
- **D. Class token ablation** (section 4).

## 12. What must survive from the old page

- **Section ids** `borrow`, `reader`, `shapes`, `habits`, `resize` (add new ids around them; suggested: `borrow` intro, `habits` locality or inductive bias, `shapes` the model, `reader` readout, `resize` position and resolution). The old titles ("Hire a reader") must become technical.
- **`book/exercises/vit.yaml` `vit`:** the prompt follows section `reader` (two gulls, one sky, scores 2, 2, 0 → about 47% each, 94% together). Recall anchors: `reader` ("class token is a learned query…"), `resize` ("A new image size breaks only the position table. Interpolate its grid."). Keep a gull example in `reader`.
- **`checks/vit.py`** asserts `vit_size(...)` = 86,567,656 and the bare counts. Keep that function and its sample inside `<CodeOnly>`; move the check if the sample moves.
- **Keep:** the static SVG shapes figure (224 → 196×768 → 197×768 → 12 blocks → 1000; may stay beside `vit-model.webp`), the 12d² estimate, 86M, 197 and 577 rows and the factor 8.6, B/16 vs B/32 factor 15.5, the Check yourself items (no position table; read a patch row instead; B/32 speed; no causal mask), CLIP's extra layer norm, TinyCLIP's 197 rows × 768.
- **Old code sample** `x = blocks(x)` pseudocode: it has no block internals and no head reshape; it may stay as is.
- **Fix in the old text:** "With 14 to 300 million images the order changes" (at 14M ViT roughly matches BiT; it leads at JFT scale); "Attention then treats every pair of patches alike" (alike up to what contents and position vectors say).
- Browser tests: no `vit`-specific string found by grep in `tools/*.mjs` or `book/exercises/vit.yaml` beyond the above.

## 13. Figures (`public/figures/vit/`, all under 50 KB, checked at 390 px)

| file | caption to use | source |
|---|---|---|
| `vit-model.webp` | Top: patches are embedded, a class token and position vectors are added, and a plain encoder follows. Bottom: one pre-LN encoder block. Their D is our d. | Dosovitskiy et al., Fig. 1, p. 3 (stacked) |
| `learned-heads.webp` | Attention centres of nine heads in one layer during CIFAR-10 training with quadratic position scores; the black square is the query. By epoch 300 several heads sit on neighbouring pixels and others farther away. Solid and dotted circles hold 50% and 90% of each head's weight. | Cordonnier et al., Fig. 3, p. 7 (rearranged 2×2) |
| `data-size.webp` | Top: transfer to ImageNet after pre-training on 1.3M, 14M and 300M images; the grey band spans BiT ResNets. Bottom: 5-shot accuracy after pre-training on subsets of JFT with one recipe. | Dosovitskiy et al., Figs. 3 and 4, p. 7 (stacked) |
| `augreg.webp` | Augmentation and regularisation against data: the horizontal arrows join results of similar accuracy from datasets ten and twenty times apart. | Steiner et al., Fig. 1, p. 2 |
| `position-similarity.webp` | Cosine similarity between each learned position vector and all others, ViT-L/32: each tile peaks at its own place and is bright along its row and column. | Dosovitskiy et al., Fig. 7 centre, p. 9 |
| `shifted-windows.webp` | Attention inside windows, with the partition shifted in the next layer so that neighbouring windows exchange information. | Liu et al., Fig. 2, p. 2 |

Map notation: Cordonnier's N_h, D_h, D_p, Δ are our h, d_h, position dimension, offset δ; ViT's D is our d, its k (heads) our h.

## 14. Not opened or not verified

- Not opened: LeCun 1989/1998, Parmar et al. 2018, iGPT, Ng 2004, Andreoli 2019 (cited by Cordonnier as closest prior unification), the Li et al. OpenReview page (withdrawal seen only in a search result), Cordonnier's OpenReview reviews and code.
- "No published patch theorem" rests on two web searches, not a citation trawl.
- Li, Zhang, Arora: abstract and pp. 1-2 only; theorem statements not read.
- Figure 4 values are read by eye. Steiner Table 3 was read on the page image.
- MAE resolution, SAM step cost, ConvNeXt intermediate steps (read from extracted figure text): not re-checked on page images.
- Bishop link is the publisher's PDF; page numbers are of the local copy.
- Ramachandran and Bello: abstracts and headline tables only.
- Saved PDFs: `library/papers/{vit, deit, howtotrainvit, cordonnier-conv, convnext, convnets-scale, li-patchconv, swin, convstem, convit, ramachandran19, nonlocal, bello19, vitsam, mae, lza21, clip}/paper.pdf`.

## Check-yourself ideas (ours)

1. A kernel 5×5 with patch 16: how many patch offsets does an output patch read? (9.) With patch 2? (r = 2 = P, still 9; with patch 1, 25.)
2. All training and test images have their 196 patches permuted by one fixed permutation. What happens to ViT's accuracy distribution, and to a ResNet's? (Unchanged; degrades.)
3. In the nine-head construction set α = 0. What does each head output? (The mean of all pixels; the layer is mean times Σ_δ W_δ.)
4. Why can the quadratic encoding not implement Proposition B?
5. A model is fine-tuned at twice the image side. Which parameters change shape?
