# Source pack: `structured`

"Ours" marks a derivation or example made for this pack. The arguments are standard linear algebra and probability: check them, credit a published version where one is named, and present none as new. Page numbers are PDF pages of the linked file (for the arXiv papers they equal the printed ones). "Code" means TinyCLIP at commit [`ad981bf`](https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c), read locally in `library/papers/repo/TinyCLIP`.

## 0. Assignment

- Chapter id `structured`, tier **full** (3,000+ words; all six depth moves). Title "Structured pruning". Question in `src/graph.ts`: "Why can sparse weights leave runtime unchanged?" Gist: "Removing whole heads or channels shrinks the dense operations themselves."
- Graph: needs `redundancy`, `heads`. Needed by `learned-masks`, `inheritance`.
- Anchor of the cluster: covers the core of `redundancy`, `magnitude`, `lottery`, `learned-masks`. All four pages are already written and keep their own pages. State their results briefly and link for detail.

**The one question that can carry the chapter: what must be deleted, and together with what, for a zero to become a smaller multiplication?**

**Order of ideas.**
1. Zeroing 90% of a matrix leaves its shape, so a dense kernel does the same work. What unit changes the shape? A unit's outgoing map together with its incoming map.
2. What does a block cost, in weights and in arithmetic? The two differ.
3. How were units or weights chosen first? Magnitude, then curvature; the reset control asks whether values or shape matter.
4. **Main result:** the masked network and the sliced network compute the same function, with exact conditions.
5. The residual width is shared, so one gate there reaches every layer, including normalisation.
6. Choose units by training gates under a size target; the expected size is a product of probabilities.
7. What did TinyCLIP's released code do, and does a smaller parameter count give a proportionally faster model?

## 1. The entry, corrected

**Essence (keep).** A binary gate on a hidden unit or attention head selects matching slices of adjacent linear maps. Removing those slices implements the gated function with smaller dense matrices, provided the residual width and each surviving head's width stay fixed.

**Question (keep).** How can a student learn which weights to inherit under a shared parameter budget for two encoders?

**Main result (keep, with three added conditions).**
1. The gate acts **after** the elementwise activation. A fractional gate is allowed if it is folded into the **outgoing** weights.
2. To cut a residual coordinate, every normalisation must compute its mean and variance over the **retained** coordinates only. The sliced network then equals the masked network that does this, which differs from one that zeroes coordinates and normalises over the full width.
3. Each surviving head keeps d_h, its keys and values are not shared with a removed head, and dropout is off.

The counts stand: one hidden unit at residual width d saves 2d weights and one bias; one head saves 4 d d_h weights, plus 3 d_h biases if Q, K, V have biases (the output bias has size d and stays).

**Corrections to the entry.**
- **p and q.** The entry defines p and q as expected and target fractions *removed*. That matches the released code. The paper is not consistent: its equation 8 sums the masks, so p as written is the fraction **retained**; Algorithm 1 footnote 1 writes `q_i = 1 − i·25%` (retained) and footnote 2 says q "increases linearly from 0" (removed) ([TinyCLIP](https://arxiv.org/pdf/2309.12314) pp. 4-5). Say "we take p as removed, as the code does", and do not quote equation 8 as a removed fraction. The `learned-masks` chapter states p as removed without noting this.
- **Equation 7 against code.** Confirmed: two-sided in the paper, one-sided in code (section 7.4).
- **A second discrepancy, not in the entry.** With residual-width gates, the released `prune()` multiplies the final projection by the retained gate values, which the masked forward pass never did (section 6.4). Compaction in the released code is therefore an initialisation, not an exact copy.
- **Widths.** Supplement Table 9 gives image 537 of 768 and text 508 of 512. Main-paper section 4.3 and Figure 5 give 768 → 526 and 512 → 511 for "50% sparsity" ([p. 7](https://arxiv.org/pdf/2309.12314)). The paper does not say whether these are different runs. Quote Table 9 and name it.

**Sections.**
1. Introduction and history of pruning.
2. Parameter counts and dense arithmetic.
3. Magnitude pruning and initialisation controls.
4. Compaction of feed-forward layers and attention heads (then the shared residual width).
5. Hard-concrete gates and expected parameter count.
6. Learned masks and measured throughput.
Then Limits, Check yourself, Appendix.

**Neighbours.** `redundancy` owns the block ledger and the crossover lengths. `magnitude` owns the Taylor cost of a deletion and the rescaling example. `lottery` owns the reset control. `learned-masks` owns the gate derivation in full. `heads` owns multi-head attention. **`affinity` owns** the distillation loss, manual inheritance (which channels and layers are sliced), progressive stages, recovery after a cut, and the inheritance ablations (Tables 2, 3, 4, 6 of TinyCLIP). This chapter returns the compact checkpoint to `affinity` and does not teach recovery.

**Core statement candidate.**
> **The compaction identity.** A unit that is computed by one linear map and read by another can be removed by deleting a column of the first and a row of the second. The smaller dense network is the masked network exactly. Nothing in this says it is as accurate as the original.

## 2. What must survive from the old chapter

`book/chapters/structured.mdx`, about 700 words. Keep:
- Section ids `why`, `channel`, `head`, `shared`, `choose` (titles may change). No `book/exercises/structured.yaml` entry and no browser test names this chapter. No link elsewhere targets one of its sections.
- **Python snippet** in `head` (d=8, h=4, d_h=2, m=1): `tools/chapters.ts` requires every `~~~python` block to appear verbatim in `checks/structured.py`. Change both together.
- **`figures/structured/cuts.svg`**: written by `checks/structured.py` (d=512, d_h=64, one of eight heads). Our schematic.
- **`figures/structured/heads.webp`**: Michel et al. Figure 3, stacked, with its caption.
- `checks/structured.py` also asserts FFN and attention compaction, 131072 = 4·512·64 = one eighth of 4·512², 2·512+1 = 1025, gate derivatives against finite differences and Michel's Table 4 speed-ups. Keep the script; add to it rather than replace.
- Examples worth keeping: the three `<details>` questions (a `full` chapter needs at least three), the importance score I_m with its equation, the timing result at batch sizes 1, 4, 16, 64.
- Also required by `tools/chapters.ts`: the chapter contains math and a question mark, and every `<img src>` exists.

The old text is consistent with what was checked. Its one gap: it says the masked and compact outputs agree with dropout off, without the normalisation condition needed for the residual width.

## 3. Section 1: introduction and history of pruning

### 3.1 Opening argument

The student can multiply matrices and count parameters. A dense kernel reads every entry of `W`, zero or not, so scattered zeros change neither the shape nor the number of multiply-adds. Han et al.'s network lost most of its weights and yet its matrices kept their sizes. Murphy says it directly: sparse topologies "are not widely used, since modern GPUs are optimized for dense matrix multiplication, and there are few computational benefits to sparse weight matrices", whereas group sparsity can remove whole pieces ([pml-book](https://probml.github.io/pml-book/book1.html), PDF p. 485).

Qualify "sparse never helps": sparse kernels and sparse hardware do exist. The accurate claim is that an ordinary dense multiply gets no faster.

### 3.2 Dated history with credit

| Year | Work | Step | Source opened |
| --- | --- | --- | --- |
| 1989-1990 | Janowsky; Mozer and Smolensky ("skeletonization"); Karnin | magnitude pruning and relevance or sensitivity scores | **not opened**; dates and credit from [Blalock et al.](https://arxiv.org/pdf/2003.03033) pp. 1, 4 |
| 1989 (NIPS 2, printed 1990) | LeCun, Denker and Solla, **Optimal Brain Damage** | delete by second-derivative saliency h_kk u_k²/2, retrain | [paper](https://proceedings.neurips.cc/paper/1989/file/6c9882bbac1c7093bd25041881277658-Paper.pdf) pp. 1-6 |
| 1993 | Hassibi and Stork, Optimal Brain Surgeon | uses the full Hessian | **not opened**; per [Liu et al.](https://arxiv.org/pdf/1810.05270) p. 3 and [Li et al.](https://arxiv.org/pdf/1608.08710) p. 2 |
| 2015 | Han, Pool, Tran and Dally | train, threshold, retrain; 9x (AlexNet) and 13x (VGG-16) fewer parameters | [paper](https://arxiv.org/pdf/1506.02626) pp. 1-7 |
| 2016-2017 | Li et al., filter pruning | remove whole filters by L1 norm, so dense libraries benefit | [paper](https://arxiv.org/pdf/1608.08710) pp. 1-3 |
| 2018 | Louizos, Welling and Kingma | hard-concrete gates for an expected L0 penalty | [paper](https://arxiv.org/pdf/1712.01312) pp. 3-6 |
| 2019 | Frankle and Carbin | reset control: the lottery ticket hypothesis | [paper](https://arxiv.org/pdf/1803.03635) pp. 1-5 |
| 2019 | Michel, Levy and Neubig; Voita et al. | many attention heads are removable (gradient score; gates on heads) | [Michel](https://arxiv.org/pdf/1905.10650), [Voita](https://arxiv.org/pdf/1905.09418) |
| 2019 | Liu et al. | training the pruned shape from scratch often matches fine-tuning | [paper](https://arxiv.org/pdf/1810.05270) |
| 2022 | Xia, Zhong and Chen, CoFi | joint gates on layers, heads, channels, residual width | [paper](https://arxiv.org/pdf/2204.00408) pp. 3-4 |
| 2023 | Wu et al., TinyCLIP | those gates on both towers of CLIP, one shared budget; code adapted from CoFi's | [paper](https://arxiv.org/pdf/2309.12314), [`l0module.py`](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/l0module.py) line 1 |

Blalock et al. note that Han et al. reintroduced Janowsky's magnitude criterion (p. 4). Do not call Han et al. the first to prune by magnitude. OBD itself says magnitude deletion is already "a reasonable initial strategy", retraining included, and cites earlier weight-decay and gating schemes, including Mozer and Smolensky's "gating coefficients" (p. 599). So gates are older than 2018.

**Han's procedure** (p. 3): train to learn which connections matter; remove those below a threshold; retrain the survivors, keeping their values rather than reinitialising. Retraining "is critical". Figure: `units-removed.webp`.

**Heads suggest a unit that does change shapes.** Michel et al. mask one head at a time at test time. In the WMT encoder's self-attention only 8 of 96 heads cause a statistically significant change (p<0.01), and half of those *raise* BLEU (base 36.05) ([Table 1, pp. 3-4](https://arxiv.org/pdf/1905.10650)).

## 4. Section 2: parameter counts and dense arithmetic

Derivation and crossover lengths live in `redundancy`; restate the result.

For one block with total attention width d = h d_h, FFN width f, batch B, N tokens, ignoring biases and norms:
- weights: attention 4d², FFN 2df;
- multiply-accumulates (MACs) in projections: BN(4d² + 2df);
- extra attention MACs (scores and value mixing): 2BN²d.

With d=512, f=2048, N=77: attention 1,048,576 weights, FFN 2,097,152; per sequence 161M FFN MACs, 81M attention projections, 6M score and value products (`redundancy`, checked there). High cost alone is no evidence of redundancy: only removing something and measuring can show that.

**After pruning, d ≠ h d_h** (ours, important). Heads keep width d_h while the residual width shrinks to d' and the head count to h'. The block is then

  weights P(d', h', f') = 4 d' d_h h' + 2 d' f',
  MACs = BN(4 d' d_h h' + 2 d' f') + 2 B N² h' d_h.

The last term **does not depend on d'**. Cutting residual coordinates leaves score and value arithmetic unchanged; only removing heads reduces it. TinyCLIP's pruned image tower has d'=537 while h' d_h averages 9.3·64 = 595.

**Savings interact** (ours; computed). d=512, d_h=64, h=8, f=2048, one block, 3,145,728 weights:

| Cut | Weights saved |
| --- | --- |
| one head | 131,072 |
| 64 residual coordinates | 393,216 |
| both together | 507,904 |
| sum of the separate savings | 524,288 |

The overlap, 16,384 = 4·64·64, is the set of weights that both cuts would delete. So "parameters saved per head" is not a constant: it depends on which residual coordinates survive, and a greedy list of per-unit savings cannot be added up.

## 5. Section 3: magnitude pruning and initialisation controls

### 5.1 Magnitude, and why it is a heuristic
The obvious first design: zero the smallest weights and expect speed. It fails twice. Shapes are unchanged (section 3.1), and size is not the cost of removal.
- Cost of one deletion: L(w − w_i e_i) − L(w) = −g_i w_i + H_ii w_i²/2 + remainder (`magnitude`). Appendix A derives OBD from it.
- Rescaling (from `magnitude`, reuse its numbers): y = v1 ReLU(u1 x) + v2 ReLU(u2 x) with (u1,v1,u2,v2) = (2, 0.4, 0.5, 1) gives 1.3x for x>0, and the smallest weight is v1, whose unit supplies 0.8x. Rescaled by c=1/2 to (1, 0.8, 0.5, 1), same function, the smallest is u2, in the other unit. Holds for c>0, ReLU, bias-free (with biases, scale the bias too).

### 5.2 Han's numbers ([Han et al.](https://arxiv.org/pdf/1506.02626))
Table 1 (p. 4): LeNet-300-100 267K → 22K (12x), top-1 error 1.64% → 1.59%; LeNet-5 431K → 36K (12x), 0.80 → 0.77%; AlexNet 61M → 6.7M (9x), 42.78 → 42.77%; VGG-16 138M → 10.3M (13x), 31.50 → 31.34%. The count of FLOPs falls less, and only if zeros are skipped: AlexNet weights 9x but FLOPs 3x (Table 4, p. 6); LeNet-5 12x against 6x (Table 3, p. 5). Without retraining accuracy starts to drop at 1/3 of the connections, with retraining at 1/10 (p. 6). Retraining the pruned AlexNet took 173 hours against 75 for the original (p. 5).

### 5.3 The reset control ([Frankle and Carbin](https://arxiv.org/pdf/1803.03635), pp. 2-5)
Initialise θ0, train, prune p% by magnitude, **reset survivors to θ0**, repeat. Then keep the final mask and compare training from m ⊙ θ0 with m ⊙ θ0' for a fresh draw θ0'. Same mask, schedule and data; only values differ. After r rounds at rate p about (1−p)^r remains: 0.8^7 ≈ 0.21.
- LeNet on MNIST, P_m = 21% of weights left: the original values reach minimum validation loss 2.51x faster than reinitialised and are half a point more accurate; reinitialised nets lose original accuracy at 21.1% remaining, winning tickets at 2.9% (p. 4).
- Figure `lottery-reinit.webp`.
- TinyCLIP does **not** do this experiment: it inherits *trained* values, as fine-tuning does.

### 5.4 Where the hypothesis stops
- Deeper nets need a lower rate or warm-up: for ResNet-18 no winning tickets were found at the original rate 0.1 even with warm-up, while VGG-19 had them with warm-up (pp. 7-8). Experiments are MNIST and CIFAR-10 only, and the masks are unstructured (stated limitations, p. 9).
- [Liu et al.](https://arxiv.org/pdf/1810.05270) (p. 11): with learning rate 0.1 the winning-ticket start does no better than random for unstructured pruning on CIFAR-10; it helps at 0.01, at lower accuracy. For structured pruning it does not help at either rate (p. 10).
- [Frankle et al. 2020](https://arxiv.org/pdf/1912.05671): at initialisation, iterative magnitude pruning finds no matching subnetworks for VGGs and ResNets on CIFAR-10 and ImageNet at nontrivial sparsity (p. 2); rewinding to weights from early in training (rather than step 0) recovers them, e.g. ResNet-50 on ImageNet becomes stable at epoch 18, about 20% of training (pp. 2, 4-5).

### 5.5 Does inheritance matter? The dispute
- [Liu et al.](https://arxiv.org/pdf/1810.05270) (pp. 1-2, 5): for structured CNN pruning, training the pruned architecture from scratch matched or beat fine-tuning. Table 1 (p. 5), L1 filter pruning, accuracy: VGG-16-A fine-tuned 93.41, from scratch 93.62 (same epochs) and 93.78 (same compute); ResNet-34-A on ImageNet 72.56 vs 72.77 and 73.03. Their reading: the shape matters more than the inherited values. They allow that a pretrained model saves training time.
- [Blalock et al.](https://arxiv.org/pdf/2003.03033) (pp. 3-4), 81 papers: "when holding the number of fine-tuning iterations constant, many methods produce pruned models that outperform retraining from scratch with the same sparsity pattern", at least at large pruning amounts. These statements concern different budgets and pruning kinds; do not present either as settled.
- [Voita et al.](https://arxiv.org/pdf/1905.09418) Table 2 (p. 7), English-Russian WMT BLEU, pruned-from-trained against same head layout from scratch: 29.36 vs 28.95 (12/21/25 heads), 28.90 vs 28.41 (5/9/12); baseline 48/48/48 heads 29.6.
- TinyCLIP's one-epoch comparison (37.8 without inheritance, 54.0 manual, 54.9 learned masks, Table 3) belongs to `affinity`. It is a short-budget comparison and has no from-scratch run of the learned shape to convergence.

## 6. Section 4: compaction (main result)

### 6.1 Feed-forward channels (complete proof, ours)

Let X ∈ R^{N×d}, W1 ∈ R^{d×f}, b1 ∈ R^f, W2 ∈ R^{f×d}, b2 ∈ R^d, φ elementwise, m ∈ {0,1}^f, J = {j : m_j = 1}. Then

  φ(X W1 + b1) diag(m) W2 + b2 = φ(X W1[:,J] + b1[J]) W2[J,:] + b2.

*Proof.* Entry (n,k) of the left side is Σ_{j=1}^{f} φ((X W1)_{nj} + b1_j) m_j W2_{jk} + b2_k. Terms with m_j = 0 vanish. The factor φ(...) for j in J uses only column j of W1 and b1_j, because φ acts coordinate by coordinate. What remains is entry (n,k) of the right side. ∎

Removed: column j of W1 (d), b1_j (1), row j of W2 (d): **2d+1**.

Conditions and remarks:
- *Elementwise φ.* A softmax or a normalisation across channels would couple them.
- *Gate position.* The gate multiplies after φ. A zero placed before φ leaves φ(0) W2[j,:]; for ReLU and GELU φ(0)=0, for a sigmoid it is a constant that must be moved into b2.
- *Fractional gates.* For z_j in (0,1], diag(z_J) W2[J,:] is a new outgoing matrix, so the sliced network is still exact. Folding into W1 would not be, for general φ.

**Worked example** (ours). d=2, f=3, ReLU, x=(1,2), W1 = [[1,0,−1],[0,1,1]], b1=(0,−1,0), W2 = [[1,0],[2,1],[0,3]], b2=0. Pre-activations (1,1,1). With m=(1,0,1) the output is 1·(1,0) + 0 + 1·(0,3) = (1,3). Deleting column 2 of W1, b1_2 and row 2 of W2 gives the same (1,3). Without the gate it was (3,4), so compaction preserved the masked output, not the original.

### 6.2 Attention heads (complete proof, ours; mask notation from Michel et al.)

  MHA(X) = Σ_{m=1}^{h} ξ_m H_m(X) W_O^m + b_O,
  H_m(X) = softmax(X W_Q^m (X W_K^m)^T / √d_h) X W_V^m,

with W_Q^m, W_K^m, W_V^m ∈ R^{d×d_h} (plus optional biases) and W_O^m ∈ R^{d_h×d} ([Michel et al., section 2.3, p. 3](https://arxiv.org/pdf/1905.10650); their formula puts W_o inside each head). Head layout: [Murphy](https://probml.github.io/pml-book/book1.html) PDF pp. 557-558, equations 15.55-15.56 and Figure 15.24.

*Claim.* For ξ ∈ {0,1}^h with J = {m : ξ_m = 1}, MHA(X) = [H_m]_{m∈J} [W_O^m]_{m∈J} + b_O, the second factor stacked by rows.

*Proof.* The softmax runs over keys within one head, so H_m depends only on that head's d_h columns of W_Q, W_K, W_V. Concatenating heads turns the sum over m into a block product [H_1 ... H_h][W_O^1; ...; W_O^h]. Blocks with ξ_m = 0 contribute nothing and can be deleted on both sides. ∎

Removed: 3 d d_h weights in Q, K, V, d_h d in W_O, so **4 d d_h**, plus 3 d_h biases. The output keeps width d.

Fails when: heads share keys and values (multi-query or grouped-query attention, `gqa`); the head count is changed by repartitioning the same d_h h columns (no weights saved, and each head's √d_h scale changes); dropout is on, since it draws masks of different shapes.

### 6.3 The shared residual width (ours)

A residual coordinate k is written by the patch or token embedding, the positional embedding and every block, and read by every block. One gate e_k must therefore cover, in one tower: the embeddings (patch convolution output channels, class token, positions, or token table and positions); `ln_pre`; in each block `ln_1`, the input rows of W_Q, W_K, W_V, the output columns of W_O and its bias, `ln_2`, the input rows of W1, the output columns of W2 and b2; the final norm; and the input rows of the output projection. TinyCLIP shares one `m_embed` across all layers for this reason ([section 3.2, p. 4](https://arxiv.org/pdf/2309.12314)); CoFi does too and adds that only a small number of dimensions are pruned (e.g. 768 → 760) yet it helps ([p. 4](https://arxiv.org/pdf/2204.00408)).

*Claim.* Let K be the retained coordinates. Suppose each normalisation computes its statistics over K only and each writer's output is multiplied by the gate. Then, for binary e, the sliced network's residual stream equals the masked stream restricted to K after every block.

*Proof by induction on depth.* It holds after the embeddings. Normalisation over K gives, on K, exactly the sliced normalisation, and zeros elsewhere. A linear map reading that output gets nothing from dropped coordinates, so X W = X[:,K] W[K,:]. The block's output restricted to K uses columns K of W_O or W2. Adding it to the residual preserves the identity on K. Dropped coordinates of the residual may hold any value, but nothing reads them. ∎

**Why the statistics matter.** LN_K(x)_k = γ_k (x_k − mean_K) / √(var_K + ε) + β_k. Zeroing coordinates and normalising over all d changes mean_K and var_K, so it is a different function. A random-input check gave a largest entrywise gap of 0.26 between the two (ours). The code implements the subset form: [`LayerNorm.forward`](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/model.py#L43) selects the retained indices, normalises and scatters back.

Heads and FFN channels are local: their number may differ between blocks. The residual width may not.

### 6.4 What the released code folds in (read from code)

`prune()` slices and also multiplies gate values into outgoing weights: MLP [`model.py` 139-166](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/model.py#L139), attention [170-206](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/model.py#L170), vision tower [545-569](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/model.py#L545), text tower [820-845](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/model.py#L820). PyTorch stores a linear weight as output × input, so its rows and columns are the transpose of ours. Head, channel, block-output and embedding gates are folded where the masked pass applied them. **The final projections are not**: the masked pass calls the final norm with `hidden_z`, which zeroes dropped coordinates but does not scale retained ones (lines 530 and 790), while `prune()` multiplies `proj` and `text_projection` by `hidden_z`. The retained gate values are never exactly 1 (section 7.3), so the sliced towers' outputs differ from the masked ones by that factor on each retained coordinate before the projection. Training continues afterwards, which can absorb it. Nothing was run on a TinyCLIP checkpoint to size the effect.

## 7. Section 5: hard-concrete gates and expected parameter count

`learned-masks` derives the gate at length. The anchor needs the law, the three probabilities, the count and the code.

### 7.1 Law ([Louizos et al.](https://arxiv.org/pdf/1712.01312), equations 10-11, p. 4)
u ~ U(0,1), s = σ((logit u + a)/b), z = min(1, max(0, s(r−l) + l)), with b>0 and l<0<1<r. The paper writes log α, β, γ, ζ for a, b, l, r. z is exactly 0 or 1 with positive probability and is differentiable in a for fixed u between the clips.

### 7.2 Probabilities (complete derivation)
s(r−l)+l > 0 ⟺ s > −l/(r−l) ⟺ logit s > log(−l/r) ⟺ logit u > b log(−l/r) − a. Since logit u is standard logistic, P(logit u > t) = σ(−t):

  **P(z>0) = σ(a − b log(−l/r))** (equation 12, p. 5),
  P(z=1) = σ(a − b log((1−l)/(r−1))),
  P(z=0) = 1 − P(z>0).

Pathwise derivative: ∂z/∂a = (r−l) s(1−s)/b strictly between the clips, 0 on them. Derivative of the open probability: π(1−π), with π = P(z>0).

With l=−0.1, r=1.1, b=2/3 (b log 11 = 1.5986), computed and confirmed by 4·10⁶ samples (ours):

| a | P(z>0) | P(z=1) | E[z] | paper's test gate (eq. 13) | code's gate σ(0.8a/b) |
| --- | --- | --- | --- | --- | --- |
| −2 | 0.401 | 0.027 | 0.143 | 0.043 | 0.083 |
| 0 | 0.832 | 0.168 | 0.500 | 0.500 | 0.500 |
| 2 | 0.973 | 0.599 | 0.857 | 0.957 | 0.917 |

So P(open), E[z] and the evaluation value are three different numbers. At b=0.5, a=0 each endpoint has mass 0.23, as the paper's Figure 2 labels it (`hard-concrete.webp`).

### 7.3 Expected parameter count
The count is bilinear because each weight matrix pairs a residual coordinate with a local unit. Summed over blocks and both towers, with independent gates and π = P(gate open):

  E[size] = Σ_blocks [ 4 d_h (Σ_k π_k)(Σ_m π_m) + 2 (Σ_k π_k)(Σ_j π_j) ],

k over residual coordinates, m over heads, j over channels. Linearity of expectation gives the sum; independence factorises P(both open) = π_k π_m. If two factors were the *same* gate, E[z²] for a binary gate would be π, not π². Group form in Louizos: equation 16, p. 6. TinyCLIP's equation 8 (p. 4) is this count with masks: (4 d_h Σ m_head m_embed + 2 Σ m_int m_embed)/(M_i + M_t), both towers over their combined size.

**Shared-gate example** (ours). d=512, 8 heads, d_h=64, f=2048, every π = 0.5: E = 4·64·256·4 + 2·256·1024 = 786,432, a **quarter** of 3,145,728, because each weight needs two survivors.

E[size] is not the size of any one model. TinyCLIP's deterministic mask rounds the expected number of closed gates separately in each layer ([`_deterministic_z`, lines 241-254](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/l0module.py#L241)). Ours, using that function: 12 heads with π=0.775 expect 9.3 and keep 9; over 12 such layers, 111.6 expected and 108 kept. Each kept gate then has value σ(1.2a) = 0.393, which is multiplied into the outgoing weights.

### 7.4 The penalty: paper against code

| | Paper ([pp. 4-5](https://arxiv.org/pdf/2309.12314)) | Code |
| --- | --- | --- |
| Penalty | λ(p−q) + β(p−q)², equation 7 | λ1 max(q−p,0) + λ2 max(q−p,0)² ([`train.py` 260-287](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/train.py#L260), [`l0module.py` 209-227](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/l0module.py#L209)) |
| Multiplier start | 0.01 | 10 (`l0module.py` 69-70) |
| Multiplier update | "learnable multipliers that guarantee p = q" | learning rate −0.02, i.e. ascent; the gradient is nonnegative so they never fall ([`params.py`](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/params.py) `--l0lr`) |
| Gate learning rate | 0.01 | 0.02 ([`optimizer.py` 71-99](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/optimizer.py#L71)); set to 0 after the prune step |
| Initial gates | 1 | a drawn with mean 10 and zero spread, then clamped to [ln 0.01, ln 100] after each step |

With λ=β=1 and q=0.5 (ours): at p=0.4 the paper's value is −0.09 and the code's +0.11; at p=0.6 the paper's is +0.11 and the code's 0. The paper's penalty is negative and *rewards* pruning less than the target unless λ changes sign; the code's never penalises pruning too much.

Consequences of the clamp (ours): π lies in [0.047, 0.998], so no gate is ever certainly open or closed; the deterministic value is at most 0.996. In the code's count every gate fully open gives p ≈ 0.054%, not 0, because the denominator includes FFN biases that the expected count omits. The code also counts 4 d_h output-bias-like terms per head (`4d²+4d` divided by heads), where removal actually deletes 3 d_h. Both are negligible; keep to the appendix. When both towers are pruned, one pooled p is penalised with the average of the two targets and multipliers, so one tower may be cut more than the other. The released 100%→75% script ramps the target linearly over 1,000 steps and prunes at step 3,000 ([script](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/script/auto_weight_inherit_100to75.sh)); the paper's Algorithm 1 ramps over L_M = 3,000.

Only `hidden`, `heads` and `intermediate` gates are enabled (`model.py` 648-649, 730-731); whole-layer gates exist in the module but are off.

## 8. Section 6: learned masks and measured throughput

### 8.1 What TinyCLIP learned (Table 9 and Figure 8, [supplement](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf) pp. 1-2; read from `library/papers/tiny-supp/paper.pdf`)

| ViT-B/32 | image width, heads, FFN | text width, heads, FFN | params M (image + text) |
| --- | --- | --- | --- |
| teacher | 768, 12, 3072 | 512, 8, 2048 | 88 + 38 = 126 |
| TinyCLIP 45M, automatic | 537, 9.3, 2044.7 | 508, 5, 749.4 | 45 + 18 = 63 |

Heads and channels are **averages over 12 layers**, hence 9.3. Figure 8 (`tinyclip-kept.webp`): image heads per layer 3, 2, 4, 9, 11, 10, then 12 for the last six (mean 9.25); text 8, 6, 5, 2, 5, 5, 4, 2, 2, 7, 6, 8 (mean 5). These are read from the bars. The image tower kept late heads and gave up width; the text tower kept width and gave up middle heads and many channels. The authors *speculate* this reflects information density of images and text; it is not tested.

**Check the count** (ours). Because the block count is linear in the per-layer head and channel numbers, the averages give it exactly (up to their rounding): image 12(4·537·64·9.3 + 2·537·2044.7) = 41.7M against 84.9M; text 16.9M against 37.7M. The blocks keep 47.8%; with embeddings, projections and norms the paper reports 63 of 126M. Token embeddings are excluded from the paper's counts (section 4.1).

### 8.2 Parameter count is not speed ([Table 1](https://arxiv.org/pdf/2309.12314), p. 6; V100, batch 1,024, p. 5)

Teacher: 126M, 7.4 GMACs, 2,452 image-text pairs/s.

| Model | params | MACs | throughput | ratios vs teacher (params, MACs, speed) | ImageNet top-1 |
| --- | --- | --- | --- | --- | --- |
| manual 61M | 61+29 | 5.3 | 3,191 | 1.40, 1.40, 1.30 | 62.1 |
| manual 40M | 40+19 | 3.5 | 4,641 | 2.14, 2.11, 1.89 | 59.7 |
| auto 63M | 63+31 | 5.6 | 2,905 | 1.34, 1.32, 1.18 | 63.9 |
| auto 45M | 45+18 | 3.7 | 3,682 | 2.00, 2.00, 1.50 | 61.4 |
| auto 22M | 22+10 | 1.9 | 5,504 | 3.94, 3.89, 2.24 | 53.7 |

Teacher top-1: 65.7 (LAION-2B); the same architecture trained on LAION-400M: 62.9. Halving parameters and MACs gave 1.5x to 1.9x, and a 3.9x cut gave 2.2x. The paper does not explain the gap. Candidate causes (memory traffic, kernel shapes, per-layer irregular widths) are **untested**; name them only as questions. The manual 40M and auto 45M differ in size, so their speeds do not isolate irregularity.

**Michel's batch-size experiment** ([section 4.3, Table 4, p. 7](https://arxiv.org/pdf/1905.10650)): BERT, GTX 1080 Ti, half of all heads removed, examples/s before → after: batch 1: 17.0 → 17.3 (+1.9%); 4: 67.3 → 69.1 (+2.7%); 16: 114.0 → 134.0 (+17.5%); 64: 124.7 → 146.6 (+17.5%). Heads are about a third of the parameters (p. 7). Do not attribute the small-batch result to a cause the paper does not give. CoFi cites Li et al. (2021) for only a 1.4x speed-up with one head per layer ([p. 3](https://arxiv.org/pdf/2204.00408); the cited paper was not opened).

Blalock et al. call parameter and FLOP counts a loose proxy for real-world latency, throughput, memory use and power (p. 3).

### 8.3 How much can go, and how to choose

- Michel score (keep from the old chapter): I_m = E_x |∂L(x)/∂ξ_m|, absolute value before averaging, normalised by layer in ℓ2, one forward and backward pass ([section 4.1, eq. 2, p. 6](https://arxiv.org/pdf/1905.10650)). Removing in increasing I_m, no retraining: up to 20% of heads (WMT) and 40% (BERT) without noticeable loss, sharp drop beyond (p. 6). This beat the order from one-at-a-time ablation. Encoder-decoder attention was far more sensitive: keeping one head in layer 6 cost 13.56 BLEU (Table 2, p. 4; §5).
- Voita et al. gates heads with hard concrete and prunes a converged model: 38 of 48 encoder heads removed for 0.15 BLEU on English-Russian (abstract, p. 1); fine-tuning a trained model did 0.2-0.6 BLEU better than applying the penalty from scratch (footnote 8, p. 6).
- Learned masks (TinyCLIP) choose jointly with the weights under a budget. Units interact: two duplicate units can each look removable and not both be (`learned-masks`, `together`).

### 8.4 Variants

| Method | Removed unit | Dense shapes shrink? | Chooses by | Costs and conditions |
| --- | --- | --- | --- | --- |
| Magnitude (Han) | single weight | no | size | needs sparse format/kernel for gain; retraining |
| 2:4 fine-grained structured ([NVIDIA A100](https://images.nvidia.com/aem-dam/en-zz/Solutions/data-center/nvidia-ampere-architecture-whitepaper.pdf), PDF pp. 31-33, 81) | two of every four weights | no; hardware skips the zeros | magnitude, then fine-tune | vendor claims 2x tensor-core throughput and about 2x less bandwidth; needs A100 sparse instructions; its Table 11 reports near-equal accuracy (e.g. ResNet-50 76.6 → 76.8) |
| Group lasso ([Murphy](https://probml.github.io/pml-book/book1.html) PDF p. 424, eq. 11.97) | a group, set to zero by the penalty λΣ‖w_g‖ | yes, once zero groups are cut | training penalty | also shrinks surviving values |
| Filter/channel (Li et al.) | filter and its feature map | yes | L1 norm | 34% (VGG-16) and 38% (ResNet-110) inference cost on CIFAR-10, with retraining (p. 1) |
| Head (Michel, Voita) | head slices | yes | gradient score or gates | d_h fixed |
| Hard-concrete gates (Louizos, CoFi, TinyCLIP) | any group | yes | trained under a budget | extra training phase; rounding and folding |
| Fixed slicing (manual inheritance) | leading channels, chosen layers | yes | a rule | taught in `affinity` |

Use unstructured or 2:4 sparsity when the kernel or hardware exploits the pattern; use structured cuts when the deployment runs ordinary dense kernels. That choice follows from the shapes; no accuracy threshold is claimed.

**Evidence against the whole programme.** Blalock et al.: most methods beat random pruning at large amounts, not always at small ones; a quarter of 81 papers compared with no other method and no dataset-network pair appears in even a third (pp. 1, 3-4). So comparisons across papers are unreliable.

## 9. Limits and open questions

- Compaction preserves the **masked** function. Accuracy against the original is empirical, and recovery needs training (`affinity`).
- Binary-gate theory, fractional-gate practice: exactness needs the gate to be folded exactly where it acted (section 6.4).
- A parameter budget is not a latency budget. Nothing in equation 8 prices memory traffic or the N² terms: score arithmetic is independent of d and carries no weights, so a weight count cannot see it.
- Gradient scores are first-order at ξ=1 for a finite step to 0, and rank units one at a time.
- Open for TinyCLIP: no from-scratch control for the learned shapes at full training budget, no profile explaining the throughput gap, no ablation of the one-sided penalty.

## 10. Check yourself (suggested, ours)

1. Halve d with h' and f fixed: which arithmetic term stays? (2BN²h d_h.)
2. Each gate open with probability 0.5 on coordinates, heads and channels: expected fraction of block weights? (1/4.)
3. A sliced model disagrees with the masked model only after the final norm. Which factor was folded that was never applied? (Residual gate on the output projection.)
4. Add to every head a shared K, V per group of two. Which identity breaks when you remove one head? (Its key and value columns cannot be deleted until both go.)
5. Keep the old three.

## Appendix A: diagonal curvature (OBD)

[LeCun et al.](https://proceedings.neurips.cc/paper/1989/file/6c9882bbac1c7093bd25041881277658-Paper.pdf), printed pp. 600-603. Taylor expand the objective E under perturbation δu: δE = Σ g_i δu_i + ½ Σ h_ij δu_i δu_j + higher order. Assume (1) training has converged, so g ≈ 0 ("extremal"); (2) higher order terms are negligible ("quadratic"); (3) cross terms h_ij, i≠j, are dropped ("diagonal"). Setting δu_i = −u_i gives saliency **s_i = h_ii u_i²/2**. Recipe: train, compute h_ii by a second backward-style pass (same order of cost as the gradient), delete low saliency, retrain. Their network had 2,578 free parameters; predictions of the summed saliencies matched up to about 800 deletions (30%), then diverged; with retraining about 1,500 (60%) could go with almost unchanged error. Figure `obd-magnitude.webp`. [Bishop](https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf) PDF p. 269 (section 6.4) lists identifying insignificant weights as a use of the Hessian.

Ours: (w, H_ii) = (0.1, 100) and (1.0, 0.1) give saliencies 0.5 and 0.05, so magnitude deletes the first and OBD the second. For H = [[1, −0.9], [−0.9, 1]], w=(1,1): each single saliency is 0.5 but deleting both costs 0.1; with +0.9 it costs 1.9. The diagonal sum can err in either direction.

## Appendix B: code-level counting details

Keep section 7.4's last paragraph here (bias terms, clamp bounds, pooled target).

## 11. Figures (all in `public/figures/structured/`, each < 50 KB; the five new ones were viewed at 390 px)

| File | Source | Caption to write (what to see) | Maps to |
| --- | --- | --- | --- |
| `units-removed.webp` | Han et al. Fig. 3, p. 3 | Connections vanish first; a unit goes only when nothing flows in or out | arrows are weights, circles units. Same source as `magnitude/synapses.webp` |
| `cuts.svg` (existing, ours) | `checks/structured.py` | Follow the orange slices; the other axis keeps width 512 | proof 6.2 |
| `lottery-reinit.webp` | Frankle and Carbin Fig. 4(a), p. 5: legend, test accuracy, early-stop iteration, re-stacked | Blue (original values) against orange (fresh) as fewer weights remain | P_m = fraction remaining. Same source as `lottery/tickets.webp` |
| `hard-concrete.webp` | Louizos et al. Fig. 2, p. 5, panels stacked | Point masses at 0 and 1; the noise turns a clipped line into a smooth average | log α=a, β=b, (γ,ζ)=(l,r); this plot uses b=0.5. Same source as `learned-masks/hard-concrete.webp` |
| `tinyclip-kept.webp` | Wu et al. supplement Fig. 8, p. 2, image panel above text panel | Which layers keep heads and channels; image width shrinks, text barely | orange heads, green channels, blue residual width |
| `heads.webp` (existing) | Michel et al. Fig. 3, p. 6 | Solid importance order stays flat longer than dashed ablation order | I_h = our I_m |
| `obd-magnitude.webp` (appendix) | LeCun et al. Fig. 1(a), printed p. 602 | Lower curve, curvature order, rises later than magnitude order | u = our w; axis is log MSE (dB), read right to left |

**Licences (gap).** The arXiv versions of Han, Frankle, Louizos, Michel, Wu are under arXiv's non-exclusive distribution licence, which grants readers no reuse right. No licence was found for the supplement figure or for the 1989 NeurIPS scan. The atlas already reproduces such figures with credit; whether to keep doing so is the owner's call. NVIDIA's whitepaper is not used as a figure. TinyCLIP's **code** is MIT (Copyright Microsoft).

**Missing figure.** No source draws the four matched cuts across W_Q, W_K, W_V, W_O better than `cuts.svg`. The `learned-masks` entry asks for a gate-against-u plot; it already exists as `learned-masks/gate.svg`. No FFN-channel diagram was found; draw one if wanted.

## 12. Sources to add to `book/sources.json` if cited

Present: `han`, `lottery`, `concrete`, `prunedheads`, `tiny`, `repo`, `bishop`, `murphy`, `ampere`. Missing: OBD, Li et al. filters, Liu et al., Voita et al., Frankle et al. 2020, Blalock et al., CoFi, the TinyCLIP supplement. Local copies: `library/papers/{obd,li-filters,liu-rethink,voita19,frankle-lmc,blalock20,cofi,tiny-supp}/paper.pdf`.

## 13. Not opened, not verified, and how checks were run

- Not opened: Janowsky, Mozer and Smolensky, Karnin, Hassibi and Stork, Wang et al. 2020 (the code cites it for the factor 0.8), Li et al. 2021, the Triton and Gale et al. papers.
- The supplement URL in 8.1 is the one the repo already records. It answered 403 to an automated request here, so the local copy was read.
- Reading the Figure 8 bars gives per-layer counts to about one unit.
- No TinyCLIP training, checkpoint or full model was run. Sections 5.4 and 7.4 rest on reading the code. `l0module.py` alone was loaded to check counts, clamp effects and rounding.
- Checked numerically (ours, float64): attention and FFN masked-versus-sliced agreement to 3e-14 with biases and subset normalisation; per-unit counts 4 d d_h + 3 d_h and 2d+1; the three gate probabilities by sampling; Table 9 block counts; Table 1 ratios; OBD and interaction examples. The script was temporary and is not in the repo; `checks/structured.py` was not changed or run.

## Notes for learned-masks

Line numbers in TinyCLIP at commit `ad981bf`. The chapter cites these files without them.

- `src/open_clip/l0module.py`, lines 150-254: the expected parameter count and the deterministic mask.
- `src/training/train.py`, lines 260-283: the pooled penalty.
- `src/training/train.py`, lines 333-384: at the prune step both towers are sliced once, the gate modules are removed and a new optimiser is built.
