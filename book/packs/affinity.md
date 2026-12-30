# Source pack: `affinity`, affinity mimicking

Checked 2026-12-29 against the TinyCLIP paper, its supplement, the authors' code at `ad981bf` and the papers below. Page numbers are PDF pages. **[ours]** marks a derivation or inference made for this pack; no search shows it is new, so do not call it a first result. **[App]** marks appendix material. Nothing was trained or built.

Sources: [TinyCLIP, Wu et al. 2023][tc]; [its supplement][ts]; [authors' code, MIT][code]; [CLIP-KD, Yang et al., v2][kd] and [its code][kdcode]; [MobileCLIP, Vasu et al., v2][mc]; [CLIP, Radford et al.][clip]; [DIME-FM, Sun et al.][dime]; [ALBEF, Li et al.][albef]; [PKT, Passalis and Tefas][pkt]; [Hinton et al.][hin]; [Bishop][bis] pp. 229-230 and Murphy, *Probabilistic ML: An Introduction*, pp. 84-85 (local `pml-book`) for softmax calculus.

[tc]: https://arxiv.org/pdf/2309.12314
[ts]: https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf
[code]: https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c
[kd]: https://arxiv.org/pdf/2307.12732
[kdcode]: https://github.com/winycg/CLIP-KD/blob/2a2adeb40f212673b183570120abb1ed60e04213/src/open_clip/loss.py
[mc]: https://arxiv.org/pdf/2311.17049
[clip]: https://arxiv.org/pdf/2103.00020
[dime]: https://arxiv.org/pdf/2303.18232v1
[albef]: https://arxiv.org/pdf/2107.07651
[pkt]: https://arxiv.org/pdf/1803.10837
[hin]: https://arxiv.org/pdf/1503.02531
[bis]: https://www.microsoft.com/en-us/research/uploads/prod/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf
[loss]: https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/clip_soft_loss.py#L34-L81
[train]: https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/train.py#L173-L195
[scale]: https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/train.py#L405-L530
[inh]: https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/weight_inherit.py#L54-L131
[sp]: https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/train.py#L260-L287
[scripts]: https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/script

## 0. The entry, corrected

The entry in `book/chapter-plans/affinity.md` holds. Keep its essence, question, main result, six sections and boundaries. Change or add these.

1. **History.** TinyCLIP says it is, to its knowledge, the first work on pre-training distillation of language-image models ([p. 2][tc]). DIME-FM had posted a row-plus-column KL between teacher and student image-text score matrices six months earlier ([v1, p. 4][dime]). Never write "first" for TinyCLIP.
2. **CLIP-KD's code averages the two directions** ([lines 317-319][kdcode]), although its Eq. 10 sums them ([p. 4][kd]). The old `clip-kd` answer "TinyCLIP's code averages ... where CRD adds them, so its gradient is half as large" holds for the papers' CLIP-KD equation against TinyCLIP's code, and fails code against code.
3. **Algorithm 1 is inconsistent about `q`** ([p. 5][tc]). Footnote 1 sets `q_i = 1 - i*25%`, which is the fraction retained. Footnote 2 says `q` rises from 0 to `q_i`, which only makes sense for a fraction removed. Section 4.1 gives the unambiguous retained fractions. Code targets are removed fractions.
4. **Manual and LAION "50%" are nominal.** Released manual models hold 90M and 59M of 126M parameters (71% and 47%); automatic ones 94M, 63M and 32M (75%, 50%, 25%) ([Table 1, p. 6][tc]; percentages **[ours]**).
5. **Two manual cuts do not equal one.** Code path 12 to 9 to 6 text layers keeps original layers 0-5; a direct 12 to 6 keeps 0,2,4,6,8,10 (section 4 below).
6. **Table 3's manual 54.0% does not match Table 2's 55.5%** for what reads as the same recipe (section 6). Compare only within a table.

Core statement candidate: *The current batch serves as the class list. A student imitates the teacher by matching, for every image, its distribution over captions and, for every caption, its distribution over images; a perfect match on one batch fixes the student's score matrix up to one additive constant.*

## 1. Neighbours: link, do not re-derive

- `clip`: two towers, score matrix, symmetric hard-label loss, cost. Its cell (image 3, text 1) with probabilities 0.645 (row) and 0.419 (column) under scale 10 is a ready opening: the diagonal target gives that cell zero mass.
- `soft-labels`: `log(p_i/p_j) = (v_i - v_j)/T` and `H(p,q) = H(p) + KL(p||q)`.
- `t-squared`: Hinton's factor. `temperature`: gradient of softmax with scale, limits.
- `structured`: binary gates, compaction identities, parameter counts, hard-concrete gates, the expected-sparsity penalty. **All mask mechanics live there.** Here say only that learned gates choose heads, FFN neurons and residual coordinates.
- `fitnets`: feature regression with adapters. `patient`: consistent views. `relational`, `families`: what to match.
- `repository`: launch settings. `learned-masks`: satellite.
- This anchor covers the core of `clip-kd`, `mobileclip`, `inheritance`, `stages`. Each keeps its page.

## 2. What must survive from the old chapters

No interactive figure in any of the five. `book/exercises/affinity.yaml` and `tools/browser.mjs` have no entry for them. All five have a script in `checks/` that asserts numbers and, where it draws one, an SVG byte for byte.

| Chapter | Section ids | Figures | Script |
| --- | --- | --- | --- |
| `affinity` | `problem`, `loss`, `example`, `gradient`, `temperature`, `check` | `tinyclip-fig2.webp`, `two-softmaxes.svg` | `checks/affinity.py` |
| `clip-kd` | `problem`, `losses`, `table`, `design`, `check` | `crd-fd.webp`, `scores-and-design.svg` | `checks/clip-kd.py` |
| `inheritance` | `problem`, `manual`, `automatic`, `limits`, `check` | `tinyclip-fig3.webp`, `tinyclip-fig4.webp`, `slices.svg` | `checks/inheritance.py` |
| `stages` | `problem`, `schedule`, `cost`, `released`, `check` | `schedule.svg`, `tinyclip-fig6.webp` | `checks/stages.py` |
| `mobileclip` | `problem`, `cache`, `breakeven`, `check` | `reinforced.webp`, `two-batches.svg` | `checks/mobileclip.py` |

For `affinity`, keep the three-pair example (section 3.4) so that `two-softmaxes.svg` stays valid. Keep these check-yourself items: why both softmaxes; a rotated student has zero gradient; a per-GPU candidate pool gives different targets; a wrong teacher preference is not filtered. Graph line: tier 5, `full`, parent `families`, needs `clip`, `families`, `t-squared`; "What if the classes change every batch?" `src/graph.ts` cites `tiny`, `tiny-supp`, `repo`.

## 3. The material, in the entry's order

### 3.0 History with credit

- **2015.** Hinton, Vinyals and Dean train a small model on a large model's probabilities at temperature `T`, over a fixed class list ([pp. 2-3][hin]).
- **2018.** PKT matches, within a mini-batch, teacher and student conditional distributions over the *other samples*, built from the cosine kernel `(cos+1)/2`, by KL with self excluded; widths may differ ([pp. 6-8][pkt]). So "batch neighbours as classes" predates CLIP. It uses no softmax and no image-text candidates in this loss.
- **2021.** CLIP trains both directions against the identity target ([p. 5][clip]).
- **2021.** ALBEF notes that one-hot targets penalise other reasonable matches and adds KL to the image-to-text and text-to-image distributions of a momentum average of the model itself, mixed with the hard loss at `α = 0.4` ([pp. 4-5][albef]). This is self-distillation for pre-training, not compression.
- **March 2023.** DIME-FM distils a frozen CLIP ViT-L/14 into ViT-B/32 by KL on every row and every column of the image-sentence score matrix (Eq. 5), on unpaired images and sentences. Its student keeps the teacher's text encoder and it adds further score losses ([v1, pp. 3-4][dime]).
- **July 2023.** CLIP-KD compares relation, feature, gradient and contrastive losses (v1 month from the arXiv id; read here as v2, May 2024, which discusses TinyCLIP).
- **September 2023.** TinyCLIP (arXiv; ICCV 2023) combines affinity mimicking, weight inheritance and progressive stages to shrink *both* towers ([pp. 1-5][tc]).
- **November 2023.** MobileCLIP stores teacher embeddings with the training data ([pp. 3-4][mc]).

Say what each borrowed; month order does not show who influenced whom.

### 3.1 Introduction: the class list changes

The ordinary contrastive target is the identity matrix: the partner gets 1 and every other caption 0, whatever its content ([TinyCLIP p. 3][tc]). A distilled classifier can copy preferences over fixed classes; CLIP's candidates are the captions (or images) that happen to be in the batch. Those define two questions that both models answer with a distribution of length `B`. The distributions depend on scores only, so the models need no shared coordinates or width.

### 3.2 Definitions and the loss

For model `m` (teacher `t`, student `s`), rows of `U_m` (images) and `V_m` (texts) are unit vectors, pairs in the same order, and

`S_m = 50 U_m V_mᵀ`, a `B × B` matrix (inverse temperature `1/τ = 50`).

- `P_m`: softmax along each **row** (image `i` over texts), image-to-text. TinyCLIP Eq. 2.
- `R_m`: softmax along each **column** (text `j` over images), text-to-image. TinyCLIP Eq. 3, written with the same indices `(i,j)` as `P_m`.
- `L = -(1/2B) Σ_ij [ P_t,ij log P_s,ij + R_t,ij log R_s,ij ]`.

Verified against the sources:

| Point | Paper | Code |
| --- | --- | --- |
| Directions | rows and columns of one image-by-text matrix (Eqs. 2-3, Fig. 2, [p. 3][tc]) | `image @ all_text.T` and `text @ all_image.T`, softmax on the last axis of each, so the second is the column softmax ([loss][loss]) |
| Prediction and target | `CE(Aˢ, Aᵗ)`: **student first** | `cross_entropy(student_logits, softmax(teacher_logits))` ([lines 75-77][loss]) |
| Combination | **sum**, `L_I2T + L_T2I` (Eq. 1) | **average**, each times `0.5 × α × weight`, both 1 by default ([train][train]) |
| Temperature | `τ = 1/50` ([p. 5][tc]) | `--logit-scale 50` overwrites teacher and student scale every step ([scale][scale]) |
| Hard labels | contrastive loss is an optional extra with weight 1 | `α = 1` by default, so the hard term is absent ([train][train]) |
| Teacher | OpenCLIP ViT-B/32, LAION-2B, frozen ([p. 5][tc]) | frozen, eval, features normalised ([train.py 319-327](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/training/train.py#L319-L327)) |

Note on notation: the paper's `CE(prediction, target)` is `H(target, prediction)` in `H(p,q)` notation.

**Sum against average.** `L_sum = 2 L`, so every gradient doubles. **[ours]** Under plain SGD this is a doubled step size. Adam nearly cancels a constant factor on a lone loss, but not exactly: the runs clip the gradient norm at 5 ([supplement Table 8, p. 1][ts]) and have `ε`. The factor matters for certain once a fixed-size second term is added, as with the sparsity penalty (`L = L_distill + L_sparsity`, Eq. 6, [p. 4][tc]).

**Candidate pool.** The code requires `--local-loss`: anchors are the local GPU's items, candidates are gathered from all GPUs ([loss][loss], line 29 and 34-43). All released scripts also pass `--gather-with-grad` ([scripts][scripts]), so gradients reach remote candidates and the average over GPUs is the global-batch loss. **[ours]** Without that flag, this gather routine detaches the candidates, and the gradient flows through anchors only.

Minimal code, **[ours]**, matching the released average:

```python
import torch.nn.functional as F

def affinity_loss(S_s, S_t):                  # [B, B] logits, image by text
    rows = F.cross_entropy(S_s, S_t.softmax(1))
    cols = F.cross_entropy(S_s.T, S_t.T.softmax(1))
    return (rows + cols) / 2
```

`S_t` must carry no gradient.

### 3.3 Theorem: gradient and identifiability (main result)

**[ours]** as a packaged statement; the softmax derivative is standard ([Bishop pp. 229-230][bis]; Murphy pp. 84-85). TinyCLIP proves none of it.

**Theorem.** Let `S_t, S_s` be finite `B × B` matrices and `D = S_s - S_t`.

1. `∂L/∂S_s = G = (P_s - P_t + R_s - R_t) / (2B)`.
2. `L - L* = (1/2B) Σ_i KL(P_t,i· ‖ P_s,i·) + (1/2B) Σ_j KL(R_t,·j ‖ R_s,·j) ≥ 0`, where `L*` is the mean teacher entropy.
3. `L = L*` if and only if `D = c 11ᵀ` for some scalar `c`.
4. `L` is convex in `S_s`, so `G = 0` if and only if `D = c 11ᵀ`.

**Proof of 1.** For one row with logits `s` and fixed target `p`, the loss is `-Σ_k p_k s_k + log Σ_k exp(s_k)`, with derivative `q_k - p_k`. Entry `S_s,ij` lies in row `i` and column `j`, so it collects one such term from each. Each carries `1/2B`.

**Proof of 2.** `H(p,q) = H(p) + KL(p‖q)` for each of the `2B` fixed targets.

**Proof of 3.** Every KL is nonnegative and zero only when its two distributions are equal. So `L = L*` needs `P_s = P_t` and `R_s = R_t`. Odds in row `i`: `log(P_ij/P_ik) = S_ij - S_ik`, so equal rows give `D_ij = D_ik`, that is `D_ij = a_i`. Odds in column `j` give `D_ij = D_kj`, that is `D_ij = b_j`. Then `a_i = b_j` for all `i, j`, so all are one number `c`. Conversely softmax ignores a constant added to all its inputs. ∎

**Proof of 4.** `L` is a sum of log-sum-exps plus a linear term. For a direction `W`,
`d²L/dε² = (1/2B) [ Σ_i Var_{j~P_s,i·}(W_ij) + Σ_j Var_{i~R_s,·j}(W_ij) ] ≥ 0`.
A stationary point of a convex function is a global minimum, and 3 describes the minima. ∎ Consequence: per-cell row and column errors can cancel, but never in every cell at once unless the models agree.

**Corollaries** (all **[ours]** unless cited).

- **One direction.** Matching rows only allows `D_ij = a_i`, `B` free shifts, one per image. Matching columns only allows `B` shifts, one per caption.
- **`B = 1`.** Each softmax is 1, so the gradient vanishes.
- **Shared orthogonal map.** `(U Q)(V Q)ᵀ = U Vᵀ` for orthogonal `Q`, so both towers can be rotated together without changing any score.
- **Cosines.** At equal scales, zero excess means `C_s = C_t + κ 11ᵀ` with `κ = c/50`.
- **Unequal scales** `k_s, k_t`: zero excess means `C_s = (k_t/k_s) C_t + const`. So a learnable student temperature (CLIP-KD) changes what "matching" asks of the cosines.
- **A narrow student may fail.** With embedding width `d_s`, `rank(C_s) ≤ d_s`, while `rank(C_t + κ11ᵀ) ≥ rank(C_t) - 1`. If `rank C_t ≥ d_s + 2`, no `κ` works. Unit norm adds further constraints. In TinyCLIP the output width stays 512 in the released manual configs ([model configs](https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/src/open_clip/model_configs)), so the limit is encoder capacity, not this bound.
- **Embedding gradients** (before the normalisation's own projection): `∂L/∂U_s = 50 G V_s`, `∂L/∂V_s = 50 Gᵀ U_s`.
- **[App] Changing batches.** If `D` is constant on every batch of size `B ≥ 2` from a pool, then entry `(i,j)` and the diagonal entries `(i,i)`, `(j,j)` share a batch, so one constant holds on the whole pool. With rows alone, one offset per image survives every reshuffle.

Scope: the theorem treats the `B²` logits as free. Weights move all scores together, so one score can move against its own derivative (asserted in `checks/affinity.py`). It says nothing about held-out accuracy, and the minimiser copies the teacher's errors.

### 3.4 Worked example: three pairs (computed; keep)

Cosines, images in rows:
`C_t = [[.30,.26,.18],[.22,.28,.20],[.14,.24,.26]]`, `C_s = [[.28,.20,.22],[.24,.26,.16],[.18,.18,.30]]`; scale 50.

| | row 1 | row 2 | row 3 |
| --- | --- | --- | --- |
| `P_t` | .879 .119 .002 | .047 .936 .017 | .002 .268 .730 |
| `R_t` | .982 .245 .017 | .018 .665 .047 | .000 .090 .936 |
| `P_s` | .936 .017 .047 | .268 .727 .005 | .002 .002 .995 |
| `R_s` | .876 .047 .018 | .118 .936 .001 | .006 .017 .981 |

- Loss 0.728 (summed form 1.457). Mean row cross-entropy 0.875, column 0.582. Floor 0.408. Excess 0.320. Row KLs .168, .176, 1.032; column KLs .077, .328, .140.
- Cell (1,2): teacher 0.119 by row and 0.245 by column; one-hot would ask 0. Student 0.017 and 0.047. `G_12 = (-.102 - .198)/6 = -0.050`; per cosine, `-2.50`. Descent raises the score.
- Cell (2,2), a true pair: row says too low (.727 against .936), column says too high (.936 against .665). `G_22 = +0.010`, so the soft loss lowers a true pair's score; the hard loss gives `(.727 + .936 - 2)/6 = -0.056`.
- One direction fails to identify: add 0.02 to cosine row 1 and subtract 0.01 from row 2 of `C_t`. `P` is unchanged, `R_12` jumps from 0.245 to 0.574, and the two-direction excess is 0.044.
- Temperature on teacher row 1: scale 20 gives (.649, .292, .059); 50 gives (.879, .119, .002); 100 gives (.982, .018, .000).

### 3.5 Temperature, and why there is no `T²`

Hinton's `T²` compensates soft gradients that shrink as `1/T²` when `T` is raised, so that the balance with a hard-label term holds ([pp. 3-4][hin]). Here `τ` is fixed and by default no hard term exists, and the code has no such factor. **[ours]** A multiplier would only rescale the step, except against the sparsity penalty.

Supplement Fig. 7 ([p. 1][ts]), ViT-40M/32 inherited, one LAION-400M epoch, ImageNet top-1:

| `1/τ` | 30 | 40 | 50 | 60 | 80 | 100 | 120 | 140 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| top-1 (%) | 55.0 | 55.4 | 55.5 | 55.2 | 54.2 | 54.0 | 54.2 | 54.0 |

Below 30 the curve falls off the chart; the authors say near-uniform targets prevent convergence, and above 100 targets approach one-hot. Limits: one run per point, and no tuning set separate from the reported ImageNet score is mentioned.

### 3.6 Feature regression, same-modality contrast, and what each sees

Keep these five objectives apart. `I, T` are unit image and text embeddings.

| Objective | Formula | Needs same width? | Source |
| --- | --- | --- | --- |
| Cross-modal probability matching (affinity, CLIP-KD "CRD") | match `<I_s,T_s>` distributions to `<I_t,T_t>` | no | TinyCLIP L1 |
| Cross-space matching | match `<I_s,T_t>` and `<I_t,T_s>` to `<I_t,T_t>` | yes (or adapter) | TinyCLIP L2, L3 |
| **Same-modality contrast** | `CE(<I_s,I_t>, identity)` and `CE(<T_s,T_t>, identity)`; needs negatives, targets are hard | yes | TinyCLIP L4, L5 |
| **Feature regression** | `‖I_s - I_t‖² + ‖T_s - T_t‖²` per pair; no negatives, `= 4 - 2 I_s·I_t - 2 T_s·T_t` | yes, else linear head | CLIP-KD FD |
| Interactive contrast | student anchor against teacher's *other* modality, identity target | yes (or adapter) | CLIP-KD ICL |

TinyCLIP's 19.2% for L4+L5 is **not** a feature-regression result. It never ties the student's image to the student's text ([Table 2, p. 7][tc]). The authors conjecture that same-modality interaction carries little information because the teacher was trained only across modalities ([supplement p. 2][ts]). TinyCLIP never tests feature MSE. Regression and same-modality terms see a shared rotation of the student; cross-modal probability matching does not.

**CLIP-KD** ([pp. 3-6][kd]). Student ViT-T/16, teacher ViT-B/16, CC3M+12M, batch 1024, 32 epochs, learnable `τ` starting at 0.07, and **the hard CLIP loss stays on**: `L_CLIP + λ L_KD` (Eq. 18). CRD is KL(teacher‖student) by rows and columns, `λ = 1`; KL and soft CE have the same student gradient. FD is Eq. 11 with `λ = 2000`.

| Table 1 ([p. 5][kd]), ImageNet top-1 | |
| --- | --- |
| Teacher ViT-B/16 | 37.0 |
| Student, CLIP loss only | 30.6 |
| + CRD | 31.9 |
| + FD | 34.2 |
| + masked FD | 34.1 |
| + gradient distillation | 31.5 |
| + ICL | 33.1 |
| + augmented FD | 31.4 |
| + FD + ICL | 34.6 |
| + FD + ICL + CRD | 34.9 |

- Weight sweeps ([p. 13][kd]): CRD 31.6, 31.9, 31.7, 31.2 for `λ` = 0.5, 1, 2, 10. FD 31.1, 32.3, 33.7, 34.2, 34.1 for `λ` = 10, 100, 1000, 2000, 3000.
- **Scaling of FD.** The released code uses `F.mse_loss` with its default mean over batch *and* coordinates ([lines 295-296][kdcode]), unlike Eq. 11, which sums coordinates. At width 512, `λ = 2000` multiplies Eq. 11 by about 3.9 and `λ = 10` by about 0.02 **[ours]**. Table 6's starting loss 0.079 at `λ = 10` agrees (independent unit vectors: `4/512`). The released repository may differ from the run behind the paper.
- Explanation offered: accuracy follows teacher-student feature cosine and CKA, highest for FD (Fig. 3, [p. 8][kd]). This is a correlation.
- Teachers from LAION-400M (Table 5, [p. 8][kd]), ViT-T/16 student: from ViT-B/16, TinyCLIP 40.8 against CLIP-KD 42.6; from ViT-L/14, 39.3 against 40.9. ViT-B/16 student from L/14: 55.4 against 57.5. The stronger L/14 teacher gives the smaller student less. How CLIP-KD set up TinyCLIP's inheritance for these mixed sizes is not stated.
- Rankings belong to their recipes. CLIP-KD differs from TinyCLIP in hard loss, `τ`, start, data, size and budget, and neither paper varies these one at a time against both losses. Inherited start, shared coordinates, data and capacity are **hypotheses**.

### 3.7 Cached teacher embeddings (MobileCLIP)

A teacher embedding depends only on its own input; a probability depends on all candidates. So cache embeddings and crop parameters, and form `B × B` scores after sampling.

- Stored: `m` augmentation parameter sets per image (random-resized crop, RandAugment), synthetic captions from CoCa, and embeddings from `K = 2` ViT-L/14 teachers for each view and caption ([pp. 3-5][mc]; Table 12, [p. 14][mc]).
- Online: draw one stored view and one synthetic caption; replay the crop; build a real-caption batch and a synthetic-caption batch; add their losses (Eq. 3, [p. 4][mc]).
- Loss (Eq. 2, [p. 3][mc]): `(1-λ) L_CLIP + λ L_distill`, with `L_distill` the average of the two directions of `KL(teacher_k ‖ student)` over the batch and the `K` teachers. **[ours]** Its gradient equals soft cross-entropy against the *mean* teacher probabilities, since each teacher's entropy is constant.
- Replay is not pixel-exact: students also get RangeAugment brightness, contrast and noise that teachers never saw, and train at 256 pixels while teachers used 224 ([pp. 13-14][mc]).
- MobileCLIP trains students **from scratch** ([p. 5][mc]), so it changes where targets come from, not where weights come from.
- `λ` sweep, ViT-B/16, 30k iterations (Table 3b, [p. 6][mc]): `λ = 1` gives ImageNet 61.7 and Flickr30k 72.0; `λ = 0.7` gives 60.7 and 74.2. The text says small variants use `λ = 1.0` ([p. 6][mc]); Table 12 lists KD weight 0.75 for all ([p. 14][mc]). Report the conflict or avoid the claim.
- Epoch of 12.8M samples on 8 A100s (Table 4d, [p. 6][mc]): captions generated and teachers online 21.1 h; captions stored, teachers online 4.1 h; both stored 1.3 h; plain CLIP loss on real captions 1.3 h.
- Storage (Table 4c): DataComp-12M 0.9 TB, reinforced 1.9 TB (30 views, 5 synthetic plus 1 real caption); 1B: 90 to 140 TB with 10 views.
- Saturation (Tables 4a, 4b, [p. 6][mc]): views 1, 5, 30 give ImageNet 60.6, 64.8, 64.7 and Flickr30k 69.6, 74.8, 75.7. Synthetic captions 0, 2, 5 give 60.7, 65.2, 64.7.

**[App] Replay costs (ours).** Caching saves over `n` runs or epochs when `n(A - R) > C` with `A > R`. With `A = 4.1`, `R = 1.3` h and an *assumed* `C = 100` h: break-even at 36 epochs. Raw BF16 embeddings, width 768, two teachers, 30 views and 6 captions: `2 × 36 × 768 × 2 = 110,592` bytes per image, 1.42 TB for 12.8M before compression. Recompute example (`checks/mobileclip.py`): one cached view gets teacher probability 0.948 for its caption in one batch and 0.606 in another.

### 3.8 Weight inheritance: manual and automatic

**Two roles.** The **weight source** gives the student its starting parameters. The **target teacher** gives probabilities during training. In TinyCLIP's first stage both are OpenCLIP ViT-B/32; they differ from the second stage on. The paper's introduction also calls the previous stage the "predecessor teacher" ([p. 2][tc]) and Table 4's "teacher" means weight source. Fix one name per role in the chapter.

**Manual rule** ([pp. 3-4][tc]). Cut image *width* (leading `k` channels) and text *depth* ("uniformly selecting" layers), because layer removal hurts the image tower much more (Fig. 4, [p. 7][tc]).

Code ([inh][inh]; `checks/inheritance.py`):

- Layers `j · floor(D/L)`, `0 ≤ j < L` (lines 81-86). 12 to 6: 0,2,4,6,8,10. 12 to 9: **0-8, the first nine**. 9 to 6: 0-5. 12 to 3: 0,4,8. ViT-B/16 image 12 to 10: the first ten.
- **[ours]** The manual second stage loads the 61M checkpoint (9 text layers) to make 40M (6 layers) ([scripts][scripts]), so it keeps layers 0-5 of that checkpoint, which are original layers 0-5.
- Width: the leading slice of each tensor (lines 54-61). Attention: split the stacked Q, K, V, keep the first `h_s` heads of each and the first `d_s` input columns (lines 101-117).
- Released configs (image width/depth; text depth): 61M 640/12; 9. 40M 512/12; 6. 39M/16 512/12; 6. 8M/16 256/10; 3, with text width 256.

**Cross-width inheritance is compatible only with matching structure**: same block type and head width, so leading channels and heads have somewhere to go. CLIP-KD states this as TinyCLIP's restriction ([p. 1][kd]).

**Evidence on the cuts** ([supplement Table 11, p. 3][ts]), OpenCLIP B/32 weights, LAION-400M, no distillation; the other tower is frozen:

| Cut | Start | Epochs | top-1 |
| --- | --- | --- | --- |
| text 8 layers | inherited | 0 | 24.0 |
| text 8 layers | random | 1 | 59.1 |
| text 8 layers | inherited | 1 | 62.7 |
| image 8 layers | inherited | 0 | 0.0 |
| image 8 layers | random | 1 | 41.5 |
| image 8 layers | inherited | 1 | 51.3 |
| image width 640 | inherited | 1 | 58.2 |

The width row has 61M image parameters against 60M for the depth rows.

**Choice of source** (Table 4, [p. 7][tc]; ViT-40M/32, one epoch, *no distillation*): random 36.2; CLIP B/32 52.4; OpenCLIP B/32 53.5; B/16 52.8; L/14 45.1; H/14 41.1. The best teacher by accuracy (H/14, 78.0) is the worst source. Authors credit architectural similarity; the inherited share also differs (59/126 against 59/935), so the cause is not isolated.

**Automatic selection** (mechanics belong to `structured`): gates on attention heads, FFN neurons and residual coordinates, the last shared across all layers of one tower, separate per tower, trained with `L_distill + L_sparsity`, then removed (Eqs. 4-8, [pp. 3-4][tc]). The code's penalty is one-sided, `max(target - expected, 0)` ([sp][sp]), unlike Eq. 7.

**Why the start is only a start.** Copied weights do not give copied outputs: later layers receive changed inputs, and LayerNorm over fewer channels gives different values (`x = (3,1,-1,-3)`: normalise then keep two gives (1.34, 0.45), keep two then normalise gives (1, -1); in `checks/inheritance.py`).

### 3.9 Progressive compression and recovery

**Stage fractions, verified** ([p. 5][tc]; percentages of the *original* parameters):

| Data | Stage | Retained | Removed of the preceding model | Epochs |
| --- | --- | --- | --- | --- |
| LAION-400M | 1 | 100 → 75 | 1/4 | 6 |
| LAION-400M | 2 | 75 → 50 | 1/3 | 16 |
| LAION-400M | 3 | 50 → 25 | 1/2 | 16 |
| YFCC-15M | 1 | 100 → 50 | 1/2 | 25 |
| YFCC-15M | 2 | 50 → 10 | 4/5 | 25 |

(Removed fractions are **[ours]**.) So "about 25 points per stage" is a LAION choice; YFCC breaks it. The paper says a single cut above 70% can lose much accuracy or fail to converge ([p. 4][tc]); it gives no experiment isolating non-convergence.

**Algorithm 1** ([p. 5][tc]). For stage `i`: (a) for `L_M = 3000` steps, ramp the compression target, compute affinity loss between the **original** teacher `f(x; θ_0)` and the masked student `f(x; θ_{i-1} ⊙ M_i)`, add the sparsity loss, update weights and masks; (b) set `θ_i = θ_{i-1} ⊙ M_i`; (c) continue affinity distillation against `θ_0`. Masks: initialised to 1, AdamW lr 0.01, no weight decay, `λ, β` initialised to 0.01. Manual cuts are applied at once. The **checkpoint** from stage `i-1` supplies weights; the **teacher** never changes. Scripts agree: every stage passes `--distillation-teacher ViT-B-32@laion2b_e16` ([scripts][scripts]).

**Training settings** ([supplement Table 8, p. 1][ts]): batch 32,768 (YFCC 4,096), AdamW `β = (0.9, 0.98)`, lr 1e-4, weight decay 0.2, cosine decay, 2,000 warmup steps, clip 5, 224 pixels.

**Released example scripts are not the paper run** ([scripts][scripts]):

| Item | Paper | Scripts |
| --- | --- | --- |
| Data | LAION-400M | `--train-data synthetic` |
| Epochs per stage | 6, 16, 16 | 6, 6, 6 |
| Batch | 32,768 | 1024 × 8 = 8,192 |
| Target (removed) | retained 75, 50, 25 | 0 → .25, .25 → .5, .5 → .75 |
| Ramp | 3,000 steps | 1,000 steps |
| Physical cut | after 3,000 | step 3000, 5000, 8000 |
| Mask lr | 0.01 | 0.02 (notes on `optimizer.py`) |
| `λ, β` init | 0.01 | 10.0 |

`docs/PRETRAINING.md` in the repo says to replace the data loader, and that 4 nodes are used while the scripts set 1.

**[ours]** At 400M pairs an epoch is about 12,200 steps at batch 32,768 and 48,800 at 8,192, so 3,000 mask steps are a quarter of an epoch at the paper's batch.

## 4. Evidence and limitations (entry section 6)

All ImageNet-1k zero-shot top-1. Ablations use one epoch at lr 5e-4 unless stated ([p. 5][tc]); no seeds or error bars are reported.

**Loss** (Table 2, [p. 7][tc]; supplement Table 10, [p. 2][ts]). ViT-40M/32, manual inheritance.

| Loss | top-1 | Flickr30k I→T / T→I | MSCOCO I→T / T→I | cosine to teacher, single / cross |
| --- | --- | --- | --- | --- |
| L0 contrastive | 53.4 | 71.8 / 53.1 | 44.4 / 28.7 | - |
| L1 affinity | 55.5 | 74.0 / 55.0 | 46.7 / 30.9 | .77 / .32 |
| L0 + L1 | 55.1 | 71.8 / 54.0 | 46.4 / 29.6 | .74 / .32 |
| L2 + L3 cross-space | 55.3 | 72.4 / 54.8 | 46.5 / 30.0 | .88 / .37 |
| L1 + L2 + L3 | 56.2 | 72.9 / 55.1 | 47.1 / 30.5 | .88 / .37 |
| L4 + L5 same-modality | 19.2 | 38.2 / 23.4 | 20.5 / 10.0 | .57 / .50 |
| L1 + L4 + L5 | 55.2 | 73.1 / 55.5 | 46.9 / 30.1 | .69 / .35 |

Affinity alone beats adding the hard loss here. The best ImageNet row is not the best on every retrieval column.

**Initialisation** (Table 3, [p. 7][tc], 50%, with distillation): none 37.8, manual 54.0, automatic 54.9. Retrieval I→T/T→I, Flickr: 50.2/33.4, 70.4/52.9, 73.5/55.9; MSCOCO: 29.7/16.6, 46.5/29.3, 47.9/30.8. **Caveats:** the manual row's 54.0 differs from Table 2's affinity 55.5 with no explanation; Table 3's manual row equals Table 6's first stage. **[ours]** If the automatic and manual rows are the released 50% models, they hold 63M and 59M parameters, so 0.9 points is not a same-size comparison.

**Stages** (Table 6, [p. 8][tc], to 25%, 2 epochs total): one stage 47.0 (MSCOCO 39.4/23.1); 50% then 25%, one epoch each, 49.0 (40.2/25.3). **[ours]** Equal epochs are unequal compute: with a teacher forward costing `t` and a student costing its retained fraction `r` per epoch, the costs are `2(t + .25)` and `(t + .5) + (t + .25)`; at `t = 1/3` the staged run costs 21% more, matched by about 2.4 one-stage epochs. This is a toy cost model (`checks/stages.py`), so measure step times.

**Main results** (Table 1, [p. 6][tc]). Teacher OpenCLIP B/32 LAION-2B 65.7 (65.6 elsewhere, p. 1 and p. 5). Same data baseline OpenCLIP B/32 LAION-400M 62.9. TinyCLIP LAION-400M: 63M+31M auto 63.9; 61M+29M manual 62.1; 45M+18M auto 61.4; 40M+19M manual 59.7; 22M+10M auto 53.7. YFCC-15M, teacher OpenCLIP B/16 (70.2 per p. 6): 39M/16 63.5, 8M/16 41.1. Full runs combine loss, inheritance, stages, teacher data and far more epochs, so they validate the package, not any part. A student above the 400M baseline still learns from a 2B teacher and starts from its weights.

**Cost** (Fig. 6, [p. 8][tc]): OpenCLIP B/32 from scratch takes about 287 GPU-days for 32 epochs; the paper reports 7.8× and 1.4× speed-ups to matched accuracy for stages 1 and 2. It does not count the cost of pre-training the teacher.

**Other checks** (Tables 5 and 7, [p. 8][tc]): 45M+18M is close to the teacher on many of 23 tasks and below on others (ImageNet 61.2 against 62.9 for OpenCLIP LAION-400M in Table 5). Robustness table mixes models.

**Inconsistencies to avoid quoting as exact:** retained widths after 50% automatic pruning are image 526, text 511 in [p. 7][tc], but 537 and 508 in [supplement Table 9, p. 1][ts] (leave to `structured`).

**Against the method.** A wrong teacher preference becomes a target (`α = 1`). Targets depend on the pool, so batch size changes the problem. Matching is judged by training loss, while the claim of value rests on zero-shot accuracy, which the theorem does not bound. Extension to three or more modalities and to teacher-free hard negatives is untested here.

**Open questions.** Loss-by-initialisation interaction; feature regression under inherited starts; equal-compute staged against single-stage; sensitivity to `B` and seeds.

**[App] A design to separate loss from start (ours).** Cross random/inherited with affinity/feature MSE. Fix data, architecture (sliceable from the teacher), teacher, candidate pool, hard-loss weight, crops, order, steps and tuning trials; tune `λ` per cell; three seeds each, 12 runs. Read the loss difference within each start, then the difference of differences.

## 5. Figures

In `public/figures/affinity/`, all `.webp` under 130 KB, inspected at 390 px wide (the CLIP-KD labels are small but readable). Discuss each in the text.

1. `tinyclip-fig2.webp`. *Teacher (large) and student encode the same batch; a yellow row is one distribution of `P`, a blue column one of `R`. The paper's `N` is our `B`; its `L` sums the two terms.* Wu et al., [Fig. 2, p. 3][tc].
2. `tinyclip-temperature.webp`. *Compare the flat top from 30 to 60 with the plateau near 54 from 80 on. One run per point.* [Supplement Fig. 7, p. 1][ts].
3. `tinyclip-inheritance.webp`. *Dark strip entries are kept and light ones removed; compare each tower with its smaller copy.* Right half of [`figure/TinyCLIP.jpg`](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/figure/TinyCLIP.jpg) in the authors' repository (same content as paper Fig. 3).
4. `clipkd-fig1ab.webp`. *Follow the dashed arrows: (a) compares distributions, (b) embeddings. Their `p, q` are our image-to-text and text-to-image distributions.* Yang et al., [Fig. 1(a,b), p. 3][kd].
5. `mobileclip-fig3.webp`. *Only what reaches storage is read during training; red marks the additions. Their `a^(i,j)` is our augmentation parameter set.* Vasu et al., [Fig. 3, p. 4][mc].
6. `tinyclip-fig6.webp`. *Horizontal arrows mark GPU-days saved at matched accuracy. The control is training from scratch, not single-stage distillation.* Wu et al., [Fig. 6, p. 8][tc].

Also ours: `two-softmaxes.svg` (follow cell (image 1, text 2) along its row and column).

**Licences.** Figure 3 comes from a repository under the [MIT licence](https://github.com/wkcn/TinyCLIP/blob/ad981bf308f007c4a47c1b34786cc90bbfd2c43c/LICENSE) (Microsoft; its text names "software and associated documentation files", so covering the figure is a reading; keep the notice). **Gaps** for 1, 2, 4, 5, 6: the arXiv records for TinyCLIP, CLIP-KD and MobileCLIP carry only arXiv's non-exclusive distribution licence, which grants readers no reuse, and no reuse licence was found for the CVF supplement. They are short cited excerpts, as the old chapters used them; the owner decides. The left half of the MIT file can replace figure 1 if wanted. DIME-FM and ALBEF are CC BY 4.0 but their figures were not cropped.

## 6. Check-yourself ideas

- A second caption fits image `i` equally well. What targets do the hard and affinity losses give it? (0; the teacher's probability, whatever that is.)
- Add a different constant to each row of `S_s`. Which losses change? Then add one constant to all.
- Student embeddings are a shared rotation of the teacher's: which of the five objectives in 3.6 notice? Rotate images only: what happens to affinity?
- Width 2 student, generic `10 × 10` full-rank teacher cosines: can the excess be zero? (No: rank at least 9 against 2.)
- New setting: speech clips and transcripts with a distilled two-tower retriever. Which `B × B` matrix, which softmaxes, what is cached?
- From 50% to 25% retained, what fraction of the current model goes? (Half.)
- Why can teacher embeddings be cached and teacher probabilities not?
- What happens to the gradient at `B = 1`, and with `L` summed instead of averaged?

## 7. Source files and limits of this pack

- Local: `library/papers/{tiny,tiny-supp,clipkd,mobileclip,clip,hinton,dime-fm,dime-fm-v1,albef,pkt}/paper.pdf`, `library/papers/repo/TinyCLIP`, `library/papers/clipkd-code/loss.py`, earlier code notes in `library/other/tiny-notes.md` (mask learning rate and reload path come from there and were not re-read).
- Not run: any code. TinyCLIP, CLIP-KD and MobileCLIP results are as reported.
- Not opened: DistillVLM (Fang et al. 2021), other distillation-before-2023 work beyond the three above, CLIP-KD's training scripts and arXiv v1, MobileCLIP's code. The history is therefore not exhaustive.
- Not verified: which checkpoints TinyCLIP's ablation tables used; which code revision produced any paper number; venue dates beyond the TinyCLIP arXiv comment (ICCV 2023).
