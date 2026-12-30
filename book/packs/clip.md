# Source pack: `clip`, "CLIP and its two towers"

Page numbers are PDF pages of the linked version. Everything marked **[ours]** is a derivation made for this pack and checked numerically where stated; no search of the literature shows it is new, so credit the published neighbour named beside it. Everything else was read in the PDF.

## 1. Brief

- **Entry** (book/chapter-plans/clip.md). Core: "A caption can describe several attributes without a fixed class list. Two encoders can score every pairing after one pass per input, and training in both directions asks each modality to distinguish its alternatives." Math: project pooled image and end-of-text features to width d, normalise, S = exp(t) U V^T in O(B^2 d), average cross-entropies on S and its transpose, derive dL/dS. Boundaries: recall ViT and block pooling; unlike SimCLR the diagonal is the target; transpose before normalising.
- **Tier** full (3,000+ words, all six depth moves). Part 4, parent `infonce`, needs `temperature`, `vit`, `block`. Question: "How can images and sentences share a classifier?"
- **Children:** `zero-shot`, `noise`, `siglip`, `vlm`. Also used by `affinity`, `mobileclip`, `effective-batch`, `softmax`, `simclr`, `metric-learning`.

### What neighbours already own (use and link, do not re-prove)

- `infonce`: the optimal one-directional score is log p(y|x)/p(y) + c(x), for marginal negatives (proved, with the list posterior pi_i = r_i / sum r). The symmetric pair of losses removes c(x): the only jointly optimal scores are PMI + one global constant on full support (stated and argued in its "variants" section). Information bound I(X;Y) >= log K - loss, its two gaps, monotonicity in K. Width test for one direction: D_ij = log r(x_i,y_j) - log r(x_i,y_0) must have rank <= d. Normalised vectors bound the loss below by log(1+(K-1)e^{-2/tau}). Tschannen et al.: a better bound need not mean better features.
- `temperature`: gradient (p-y)/tau, both limits, hard-negative share e^{(s_j-s_k)/tau}; CLIP learns log(1/tau), init tau=0.07, scale capped at 100.
- `simclr`: the diagonal is masked there. `moco`: queue negatives.
- `zero-shot`: classifier weights from text, prompt templates and ensembling (+1.3 and +3.5 points), adding a class, "16 of 27 datasets". State only the zero-shot result needed here and link.
- `noise`: false negatives, how often a batch holds one, multi-positive losses. `siglip`: sigmoid loss, bias, chunked computation. `effective-batch`: gathering embeddings across devices.
- `softmax` section "Let the classes be sentences": rows of a classifier replaced by sentence embeddings.

### What must survive from book/chapters/clip.mdx

- Section ids `problem`, `towers`, `loss`, `cost`, `limits` (titles may change). No `book/exercises/clip.yaml` entry and no interactive figure for this chapter.
- Figure `figures/clip/clip-fig1-training.webp` and ours `figures/clip/grid.svg`. `checks/clip.py` regenerates `grid.svg` and asserts it, so keep this example exactly:
  - cosines C (image by text) = [[.30,.20,.10],[.10,.25,.15],[.28,.05,.20]], S = 10C.
  - cell (image 3, text 1): logit 2.8, not a pair; probability 0.645 along row 3 and 0.419 down column 1. So image 3 ranks text 1 above its own text, while image 1 still ranks first for text 1.
  - row loss 0.703, column loss 0.635, L = 0.669. Gradient G_31 = (0.645+0.419)/6 = 0.177.
  - These cosines are realisable by unit vectors.
- Worked cost (B=32,768, d=512): S takes B^2 d = 5.5e11 multiplications, Bd = 1.7e7 per image, under 1% of the 6.1 GFLOPs ResNet-50 forward pass even counting adds; B^2 = 1.07e9 entries = 4.3 GB of float32. CLIP sharded it: each GPU computed only the similarities for its local batch.
- A separate encoding of each input costs 2B encoder passes; a joint image-text network would need B^2, about 1e9 per step.
- Code sample (checked, keep or adapt):

```python
import torch
import torch.nn.functional as F

B, d_i, d_t, d = 3, 8, 6, 4
image, text = torch.randn(B, d_i), torch.randn(B, d_t)         # pooled features
W_i, W_t = torch.randn(d_i, d), torch.randn(d_t, d)
U = F.normalize(image @ W_i, dim=1)                             # [B, d]
V = F.normalize(text @ W_t, dim=1)                              # [B, d]
log_scale = torch.log(torch.tensor(1 / 0.07))
S = log_scale.exp().clamp(max=100) * U @ V.T                    # [B, B]
target = torch.arange(B)
loss = (F.cross_entropy(S, target) + F.cross_entropy(S.T, target)) / 2
print(loss)
```

- Check-yourself items worth keeping: all cosines zero with B=100 gives loss log 100 = 4.6; the text tower pools at end-of-text because of the causal mask; a matched pair's derivative is (P^r_ii + P^c_ii - 2)/(2B).

The A1 exercise (zero-shot CIFAR with OpenCLIP) stays unsolved: no code that loads OpenCLIP or classifies CIFAR.

## 2. History and credit

Source for the chain: CLIP's own account, [Radford et al. 2021](https://arxiv.org/pdf/2103.00020) (cited below as R), pp. 2-3 and section 8.

- **1999.** Mori et al. trained a model to predict nouns and adjectives of text paired with images, to improve content-based retrieval (R p.2 and section 8; original not opened).
- **2007, 2012.** Quattoni et al.: more data-efficient representations from classifiers predicting caption words. Srivastava and Salakhutdinov: multimodal Deep Boltzmann Machines (R p.2; not opened).
- **2010-2013.** Joint embeddings trained with ranking or kernel-CCA objectives (Weston et al. 2010; Socher and Fei-Fei 2010; Hodosh et al. 2013) (R section 8; not opened).
- **2013, DeViSE** ([Frome et al.](https://proceedings.neurips.cc/paper_files/paper/2013/file/7cce53cf90577442771720a370c3c723-Paper.pdf), pp. 1-2). Maps images into a word-embedding space learned from unannotated text; training uses ImageNet labels. Zero-shot hit rates up to 18% across thousands of labels unseen by the visual model. So a shared image-language space and open-vocabulary prediction predate CLIP by eight years. Its predecessor WSABIE embedded images and labels jointly but could not reach new labels.
- R credits Lei Ba et al. (2015) with the first zero-shot image classifier whose weights are produced from text in CLIP's form, and dates generating a classifier from language to at least Elhoseiny et al. (2013) (R section 3.1.2, p.6).
- **2015/16, [Joulin et al.](https://arxiv.org/pdf/1511.02251).** ConvNets trained from scratch on 100M Flickr photos to predict words of titles, descriptions and hashtags (a bag-of-words multi-label task); features transferred comparably to ImageNet pretraining. This is CLIP's predictive baseline.
- **2017, Visual N-Grams** ([Li et al.](https://arxiv.org/pdf/1612.09161), Table 6 p.8). Predicts phrases (142,806 n-grams) and classifies by scoring class names with no target training: 11.5% on 1000-way ImageNet (all classes), 72.4 aYahoo, 23.0 SUN. R p.6 believes it was the first study of zero-shot transfer to existing classification datasets in this manner.
- **2020, caption prediction with Transformers.** [VirTex](https://arxiv.org/pdf/2006.06666) (Desai and Johnson): a ConvNet and Transformer trained from scratch to generate COCO captions; features match or exceed ImageNet ones despite up to ten times fewer images. [ICMLM](https://arxiv.org/pdf/2008.01392) (Sariyildiz et al.): predict masked caption words conditioned on the image.
- **2020, [ConVIRT](https://arxiv.org/pdf/2010.00747)** (Zhang et al.). Image and text encoders on paired medical images and reports, with a **bidirectional** contrastive objective, a weighted sum of image-to-text and text-to-image losses, and temperature tau; non-linear projection heads. Needed 10% as much labelled data as ImageNet initialisation on four classification tasks. **CLIP's architecture and symmetric loss are a simplification of ConVIRT**, and R says so (p.2: "a simplified version of ConVIRT trained from scratch").
- **Loss lineage** (R p.4, own words): "To our knowledge this batch construction technique and objective was first introduced in the area of deep metric learning as the multi-class N-pair loss Sohn (2016), was popularized for contrastive representation learning by Oord et al. (2018) as the InfoNCE loss, and was recently adapted for contrastive (text, image) representation learning in the domain of medical imaging by Zhang et al. (2020)."
- **What CLIP removed from ConVIRT** (R p.4): the non-linear projection (linear only, no difference seen in efficiency), sampling one sentence from the text, most image augmentation (only a random square crop), ImageNet and pretrained-text initialisation. It made temperature a learned parameter.
- **What CLIP added: scale.** VirTex, ICMLM, ConVIRT used accelerator days on 100-200k images (R p.3). CLIP used 400M pairs.
- **The problem the authors faced.** Weakly supervised successes (Mahajan et al. 2018: hashtags, +over 5% on ImageNet after fine-tuning; JFT-300M) fixed the class list at 1,000 to 18,291 with static softmax heads; natural-language methods were far behind (11.5% against 88.4% then state of the art) (R p.3).
- **Concurrent.** [ALIGN](https://arxiv.org/pdf/2102.05918) (Jia et al., Feb 2021), same two-tower contrastive design on 1.8B noisy alt-text pairs.

A change of belief worth telling: R's first approach was VirTex-like caption generation (p.4). It was too slow to scale, and they moved to contrast.

## 3. Setup and architecture

Symbols (book/notation.md): B batch, d common width, tau temperature, scale e^t = 1/tau. Images x, texts y. U, V in R^{B x d} with unit rows; S = e^t U V^T; P^r row softmax, P^c column softmax.

R sections 2.2-2.5, pp.3-6, pseudocode Figure 3 p.5:

- Data **WIT**: 400M (image, text) pairs, found by text search for 500,000 queries, up to 20,000 pairs per query. Not released. Query list: words occurring 100+ times in English Wikipedia, plus high-PMI bigrams, article names and WordNet synsets. (YFCC100M, filtered to English natural-language text, shrank to 15M.)
- Image encoder: modified ResNet (ResNet-D, blur pooling, attention pooling in place of average pooling) or ViT (class token; extra layer norm on embeddings).
- Text encoder: Transformer, base 63M parameters, 12 layers, width 512, 8 heads, BPE vocabulary 49,152, maximum length 76, causal mask (kept so a pretrained LM could be used; not explored). Feature = top-layer activation at [EOS], layer normalised, then linearly projected.
- Projections I_e = normalise(I_f W_i), T_e = normalise(T_f W_t); no bias, no MLP head.
- t initialised to tau = 0.07; logits scale clipped at 100, "necessary to prevent training instability".
- Training: B = 32,768, 32 epochs, Adam with decoupled weight decay, cosine schedule, mixed precision. Largest ResNet (RN50x64) 18 days on 592 V100s; largest ViT 12 days on 256 V100s. 32 epochs is 12.8B images seen, 405 years at one per second (R p.20). ViT-L/14@336px got one extra epoch at higher resolution and is "CLIP" in most results.
- Widths (R Table 20, p.47): ViT-B/32 and B/16 d=512; ViT-L/14 d=768.

Scoring is a single dot product: the image representation is computed before the caption is known. R section 8: this is the only interaction between the modalities, unlike cross-attention vision-language models.

### The loss and its gradient (keep from old chapter)

L = -(1/2B) sum_i (log P^r_ii + log P^c_ii).

G = dL/dS = (P^r + P^c - 2I)/(2B).

Unit vectors: dL/dU = e^t G V, dL/dV = e^t G^T U; dL/dt = sum_ij G_ij S_ij (below the cap). Row softmax is unchanged by adding a constant to a row, but column rankings change, which is what the column loss constrains. Transpose S then apply the row loss; normalising rows and then transposing gives a different matrix.

Softmax over a batch trains a "randomly created proxy" classification dataset with 1 example per class and 32,768 classes defined by language (R p.7, a good intuition).

## 4. Main result candidates and theory

Recommended spine: **"Within width d, what does CLIP's score learn?"** with two ends, the start of training (a cross-modal SVD) and the optimum (a low-rank factorisation of pointwise mutual information). `infonce` owns the unrestricted optimum, so this is the new content.

### 4.1 Recap, one paragraph [owned by infonce]

Over unrestricted score functions and independent pairs, the joint minimiser of the two population losses is s*(x,y) = log p(x,y)/(p(x)p(y)) + const, the PMI. Published for the symmetric loss: [Uesaka et al. 2025](https://arxiv.org/pdf/2404.19228), Proposition 4.1 p.4, restating Zhang et al. 2023. The finite-batch statement: the optimum of the row loss is derived from the sampling model, not from the matrix of one batch.

### 4.2 The first step is a cross-covariance SVD [ours as a two-line expansion; published in more general form by Nakada et al.]

Take linear encoders without normalisation: rows of X in R^{B x p} and Y in R^{B x q} are inputs, S = X W_i W_t^T Y^T / tau with W_i in R^{p x d}, W_t in R^{q x d}. At S = 0 every softmax is uniform, P^r = P^c = J/B (J all ones), so G = -(1/B)(I - J/B) = -H/B, H the centring matrix. Therefore

L = log B - (1/tau) tr(W_i^T C W_t) + O(||S||^2),   C = X^T H Y / B = (1/B) sum_i (x_i - x_bar)(y_i - y_bar)^T.

Checked numerically: at weights of size 1e-4, L - log B = -8.0910e-9 and the trace term = -8.0910e-9.

Add the penalty (rho/2)||W_i W_t^T||_F^2 (needed, since a linear objective is unbounded). With M = W_i W_t^T, rank M <= d, and tau fixed:

-(1/tau)<M,C> + (rho/2)||M||^2 = (rho/2) ||M - C/(tau rho)||^2 - ||C||^2/(2 rho tau^2).

By Eckart-Young the minimiser is M* = [C]_d/(tau rho), the rank-d truncated SVD of the cross-covariance. So the two towers project onto the top-d pairs of directions in which images and texts co-vary. Undetermined: any invertible A in W_i -> W_i A, W_t -> W_t A^{-T}. Conditions: linear encoders, first-order loss, no normalisation, Frobenius penalty on the product; it is not a theorem about CLIP's networks.

Second view this opens: without whitening, this is maximum covariance analysis (partial least squares), a relative of CCA, which earlier joint embeddings used (kernel CCA, R section 8). Name the relative carefully and do not claim CCA, which divides out within-modality covariances.

**Published version** ([Nakada et al. 2023](https://arxiv.org/pdf/2302.06232), pp.5-8). Proposition 2.1: for linear encoders and a general contrastive loss including CLIP's, each gradient step is the step of the SVD objective tr(W^T S(beta) W) with a "contrastive cross-covariance" S(beta), whose weights beta depend on the current scores; for a linear loss, S is exactly the centred cross-covariance (Remark 2.1, Lemma 2.1). In our notation the exact weighted version for unnormalised linear encoders is dL/dW_i = -(1/tau) X^T(-G) Y W_t, so later steps reweight pairs by how often the model confuses them **[ours, chain rule]**. Theorem 3.1 p.8: under a spiked latent-variable model, the linear-loss solution recovers the shared subspaces at a square-root-in-n rate even with mismatched pairs, as long as the fraction of mismatched pairs stays bounded below 1. They argue this can beat contrastive learning on each modality alone, under their model.

### 4.3 At the optimum: low-rank factorisation of PMI

Over N images and N texts, let Q_ij be the PMI matrix. CLIP's score matrix is e^t U V^T, rank <= d. Optimality needs e^t U V^T = Q + cJ, so rank(Q + cJ) <= d, hence rank(Q) <= d+1 is necessary. Published: Uesaka et al. section 5.1 p.6 and Proposition C.1; they conclude exact representation needs d about the number of distinct instances, and propose weighted point sets instead. The CLIP loss is not a Frobenius loss on Q, so Eckart-Young does **not** say which approximation training picks when d is too small; do not claim it does.

**Worked example [ours, checked numerically].** N concepts, uniform; the caption matches its image with probability 1-eps and is otherwise uniform: p(i,j) = (1-eps) delta_ij/N + eps/N^2. Then Q = a I + log(eps) J with a = log(1 + N(1-eps)/eps). Choosing c well, Q + cJ = a(I - J/N), of rank N-1, and no c gives lower rank. So d >= N-1 is necessary. It is sufficient even with unit vectors: take U = V = the N vertices of a regular simplex in R^{N-1} (cosine 1 with itself, -1/(N-1) with others) and e^t = a(N-1)/N. For N=5, eps=0.1: a = 3.83, e^t = 3.06. Reading: the scale carries the reliability of the captions (eps -> 0 sends a to infinity, and a cap on e^t caps what can be represented); the width carries the number of distinguishable concepts.

Scale bound: unit vectors give S in [-e^t, e^t], so row differences of at most 2e^t (200 at the cap).

**Downstream consequence [ours, one line from 4.1].** If s = PMI + const, then softmax over class prompts gives p(c) proportional to p(x|c)/p(x): the zero-shot argmax is a maximum-likelihood rule with uniform class prior, not weighted by how often each caption occurs on the web; a known prior is added as log pi_c to the logits. It assumes the prompt stands for the class under the caption distribution.

**Published bound linking PMI to classification** (Uesaka, Theorem 4.4 p.5): if the learned similarity is within Delta of PMI, the best linear classifier's excess risk is at most eps1 + eps2 + 2 Delta, where eps1 and eps2 are KL terms measuring how well disjoint sets of captions stand for the classes.

### 4.4 Rival: predict the caption

The design a student proposes first: image encoder plus language decoder. It can produce new text and need not draw negatives, and models word order by construction. R's measurement (Figure 2, p.3-4), zero-shot ImageNet accuracy against images processed: a Transformer LM (63M parameters, twice the compute of its ResNet-50) learns 3x slower than predicting a bag of words; swapping bag-of-words prediction for contrast gives another 4x. Caveats to state: the contrastive arm in that figure uses a **bag-of-words text encoder**; one dataset, one metric that favours class-name matching; curves end at 400M images; no error bars. R's explanation (conjecture): predicting exact words is harder than picking the paired text. R's limitations (p.19) suggest joint contrastive and generative training. Cost side of the contrastive choice: it needs large batches and can only rank candidates you supply.

## 5. Evidence

### Zero-shot and linear probes (R)

- ImageNet zero-shot 76.2% top-1, 95% top-5, matching the original supervised ResNet-50 with none of the 1.28M labels (p.7). Versus Visual N-Grams 11.5%: R warns the comparison is not controlled (10x data, ~100x compute per prediction, likely 1000x training compute). A CLIP ResNet-50 on YFCC100M matched Visual N-Grams' ImageNet number within one V100 GPU-day.
- Against a linear classifier on supervised ResNet-50 features: wins 16 of 27 datasets (Figure 5 p.8). Stanford Cars +28.9, Food101 +22.5; EuroSAT -37.1, KITTI distance -34.0, CLEVR counts -18.2.
- Zero-shot matches 4-shot linear probing on CLIP's own features on average; examples per class needed to match range from under 1 to 184, median 5.4, mean 20.8; ImageNet: 16 (pp.9-11). Zero-shot and fully supervised probe accuracy correlate r = 0.82; zero-shot usually 10-25 points lower.
- Linear probes: the best CLIP model (ViT-L/14@336) beats the best prior models by 2.6% on 12 datasets (Kornblith suite) and 5% on 27; wins 21 of 27 against Noisy Student EfficientNet-L2, which is ahead on ImageNet (pp.11-13). Small CLIP ResNets lose to ImageNet-21k models on the 12-set suite. ImageNet linear probe 85.4%.
- Retrieval, zero-shot (Table 13 p.46): Flickr30k image-to-text R@1 88.0, text-to-image 68.7; COCO 58.4 and 37.8. Fine-tuned systems of the time reached 73.5/57.5 on COCO.
- Data overlap with evaluation sets: median 2.2%, largest accuracy effect 0.6% (Birdsnap) (section 5, pp.18-19).

### The authors' own limitations (R section 6, pp.18-20)

About 1000x more compute estimated to reach overall state of the art zero-shot; weak on fine-grained (car models, flowers, aircraft), counting, and novel tasks (near chance); 88% on MNIST, below logistic regression on raw pixels, because such digits are nearly absent from WIT ("a naive assumption" that scale makes everything in-distribution); only chooses among supplied concepts; poor data efficiency; hyperparameters and design were guided by repeated use of validation sets, and the 27-dataset suite co-adapted with development; uncurated web data yields social biases; hard to specify some concepts in text.

Bias probes (section 7.1, pp.21-23): on FairFace with added label sets, 4.9% of images were classified into non-human categories, about 14% for Black people and under 8% for other groups; crime-related labels 16.5% for male against 9.8% for female images. Class lists change the result (adding "child" lowered both).

### ALIGN ([Jia et al.](https://arxiv.org/pdf/2102.05918))

1.8B alt-text pairs with only simple frequency filters; EfficientNet and BERT towers; temperature learned (initialised 1.0, label smoothing 0.1), converging near 1/64 (pp.4, 7). Zero-shot ImageNet 76.4 (CLIP 76.2), ImageNet-R 92.2 (88.9), ImageNet-A 75.8 (77.2), V2 70.1 (70.1); linear probe 85.5 (85.4) (Tables 4-5, p.5-6). Fewer in-batch negatives (50%, 25%) degraded results (Table 8, p.7). Zero-shot prompt ensembling added 2.9 points. So a noisy, uncurated source at 4.5x the size performs about as CLIP.

### LiT ([Zhai et al. 2022](https://arxiv.org/pdf/2111.07991)), the variant that freezes the image tower

Contrast trains only the text tower to read a pretrained image model. On 4B pairs (Table 2, p.5), ImageNet zero-shot: locked pretrained image tower 70.1, unlocked pretrained 57.2, from scratch 50.6 (CIFAR-100 70.9, 62.1, 47.9; Pets 88.1, 74.8, 70.3). With a ViT-g/14 image model: 85.2% ImageNet, 82.5% ObjectNet (p.1). Fine-tuning the image tower contrastively lowers its few-shot quality off the training distribution (Figure 4, p.6). Cost: needs a good, broadly pretrained backbone (narrowly pretrained ones do well on their own task and poorly on COCO captions, Table 3), and the image features cannot gain anything the backbone lacks. This cuts against "language supervision from scratch is the way to good image features".

### Scaling: [Cherti et al.](https://arxiv.org/pdf/2212.07143) (OpenCLIP on public LAION)

LAION-80M/400M/2B, ViT-B/32 to g/14, 3B to 34B samples seen. Zero-shot error follows E = beta C^alpha in total compute C (Figure 1, p.3): ImageNet E = 5.86 C^-0.11 for OpenCLIP, 23.18 C^-0.16 for OpenAI CLIP on WIT; ImageNet-shift datasets 11.61 C^-0.13 against 211.66 C^-0.24; COCO retrieval -0.08 against -0.05 (LAION scales better there). So the exponent depends on the training data, and no single scaling law belongs to "CLIP". Scale bottleneck: L/14 on LAION-400M barely improved from 13B to 34B samples; on 2B it did (p.7). Zero-shot (Table 1, p.2): LAION-2B H/14 ImageNet 78.0, COCO R@5 73.4, against OpenAI L/14 75.5 and 61.1. Extrapolated (p.7), not measured: g/14 at 2B and 34B samples 79.1%. Note alpha = -0.11 means halving error takes about 2^(1/0.11) = 545x compute **[ours arithmetic]**.

### Robustness to distribution shift: claim and test

R section 3.3 (pp.13-16): zero-shot CLIP shrinks the gap between ImageNet accuracy and accuracy on seven natural shifts by up to 75%. ViT-L/14@336 against ResNet-101 with equal ImageNet 76.2: V2 70.1 vs 64.3, ImageNet-R 88.9 vs 37.7, ObjectNet 72.3 vs 32.6, Sketch 60.2 vs 25.2, ImageNet-A 77.1 vs 2.7 (Figure 13). Adapting with a linear probe raises ImageNet by 9.2 points to 85.4 and slightly lowers the shift average (Figure 14). R says it could not tell whether language, data or zero-shot use was the cause.

**[Fang et al. 2022](https://arxiv.org/pdf/2205.01397)** ran the controlled test (pp.2-12): the cause is the diverse training distribution, not language supervision, set size alone, prompts or the contrastive loss. ImageNet-Captions (463,622 ImageNet images with their Flickr text): CLIP on it gains no robustness over classification on the same images. YFCC-15M: CLIP 37.9% ImageNet; SimCLR pretraining followed by fine-tuning on labels matched from captions by text search (about 11% of the data, no language model) 35.7%, with similar robustness (p.11). Language helps indirectly, by making a diverse set easy to collect. Scope: these experiments are at far smaller scale than WIT for the controlled parts.

### Compositionality: what the score ignores

- [Winoground](https://arxiv.org/pdf/2204.03162) (Thrush et al., p.6): 400 items, two images and two captions with the same words in different order. Scores text / image / group: humans 89.5 / 88.5 / 85.5; CLIP ViT-B/32 30.8 / 10.5 / 8.0; chance 25 / 25 / 16.7. Small set.
- [Yuksekgonul et al., ICLR 2023](https://arxiv.org/pdf/2210.01936) (ARO): CLIP is near chance on attribution and relations; NegCLIP's fine-tuning with swapped-word hard negative captions and hard images moved CLIP from 63 to 81 (VG-Relation), 62 to 71 (VG-Attribution), 46 to 86 (COCO order), 59 to 91 (Flickr30k order) (p.7). Chance: two choices for relation/attribution, five (20%) for order. Retrieval scores on COCO/Flickr barely fall when caption word order or image patches are shuffled (p.6). Their explanation: the retrieval task never required order, so a bag of words minimises the loss well enough (a hypothesis supported by the shuffle test).
- [SugarCrepe](https://arxiv.org/pdf/2306.14610) (Hsieh et al. 2023) **qualifies both**: in earlier benchmarks, models that never see the image (plausibility and grammar scorers) beat vision-language models, because generated negatives were implausible; NegCLIP's gains shrink to under 10 points once that is removed. With fair negatives, OpenAI ViT-L/14 scores (chance 50, human about 97-100): replace object 94.1, replace attribute 79.2, replace relation 65.2, swap object 60.2, swap attribute 62.3, add object 78.3, add attribute 71.5 (Table 6, p.9). Swaps (pure order and binding) are the weakest and do not improve with scale; object replacement nearly matches humans. Zero-shot ImageNet accuracy correlates with replace/add, not swap.
- Intuition **[ours]**: if a text tower's output were a sum of per-word vectors, "grass eats horse" and "horse eats grass" would get identical scores. The causal Transformer can distinguish them; the loss just rarely pays for doing so.

### Long tail: "zero-shot" tracks concept frequency

[Udandarao et al., NeurIPS 2024](https://arxiv.org/pdf/2404.04125): 34 models, 5 pretraining sets, 4,029 concepts from 27 downstream tasks. Zero-shot accuracy and recall on a concept rise about linearly in the **log** of its frequency in the pretraining data (Figure 2, p.5; Pearson 0.83-1.00 across CLIP panels; 17 classification and 2 retrieval datasets): exponentially more data for linear gains. Holds with similarity to test sets controlled and on synthetic pretraining data. Frequencies are estimated from captions and image tags, and correlation on observational data is the core evidence.

### The modality gap

[Liang et al., NeurIPS 2022](https://arxiv.org/pdf/2203.02053): image and text embeddings of CLIP sit in two separate regions (distance between centres 0.82). Their explanation: random deep networks map inputs into narrow cones (so the two towers start apart; this holds at random initialisation), and contrastive training preserves the gap, depending on temperature; shifting embeddings to close it raises the loss. Moving the gap changes downstream zero-shot accuracy and bias (p.8-9: widening to 0.97 reduced FairFace denigration for all groups at 0.0008 top-1 cost). Consequence: "shared space" means comparable by dot product, not that a caption's vector lies near its image's vector.

### Typographic attacks

First described in Goh et al., "Multimodal neurons", Distill 2021 (page text did not include the numbers; do not quote them). [Materzynska et al. 2022](https://arxiv.org/pdf/2206.07835), p.8: on 180 photos of 20 objects with 8 written-word attacks, CLIP classified the true object 49.4% of the time; after projecting out a learned "spelling" subspace, 77.2%. Small self-collected set; image-encoder variant not checked. Why: web images often carry the words their captions use (their Figure 2 and section 1 hypothesis).

## 6. Variants (table material)

| Variant | Change | What it buys | What it costs |
| --- | --- | --- | --- |
| Caption prediction (VirTex, ICMLM) | generate or fill words | open-ended output, order modelled | slower zero-shot learning in R Fig. 2 |
| ConVIRT | bidirectional contrast, MLP heads, medical pairs | label efficiency | small scale |
| CLIP | linear heads, learned tau, 400M web pairs | zero-shot classifier from text | batch size, fixed image vector |
| ALIGN | 1.8B noisy alt-text | no curation | more data and compute |
| LiT | freeze pretrained image tower | 70.1 vs 50.6 ImageNet zero-shot on 4B pairs | bounded by the backbone |
| NegCLIP | swapped-word hard negatives | order benchmarks up | gains partly artefacts (SugarCrepe) |
| SigLIP ([Zhai et al. 2023](https://arxiv.org/pdf/2303.15343)) | sigmoid per pair plus bias | no batch-wide softmax | see `siglip` |

## 7. Limits and open questions

Fixed-width single vector per input (4.3; Uesaka); order and binding (SugarCrepe swaps); long tail (Udandarao); reading text over objects; false negatives (`noise`); biases from web data; WIT unreleased, so OpenCLIP is the reproducible line. Open: which low-rank approximation of PMI the softmax loss selects with nonlinear networks and normalisation; whether the composition failure is the loss, the data or the single-vector bottleneck; how much of robustness is data curation.

## 8. Figures (in public/figures/clip/, all viewed)

1. `clip-fig1-training.webp` (existing). Two encoders into an N by N grid, diagonal shaded. Caption: "Follow the two encoders into the grid, whose shaded diagonal holds the real pairs. The paper's N is our B, and its I and T are rows of U and V. Radford et al., [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020), figure 1, panel 1."
2. `grid.svg` (ours, existing): "Ours, computed by checks/clip.py. One logit enters two softmaxes with different competitors."
3. `clip-fig2-efficiency.webp`. Zero-shot ImageNet accuracy against images processed for contrastive bag-of-words, bag-of-words prediction and Transformer LM; arrows mark 4x and 3x. Caption: "Read along the horizontal arrows, which compare how many images each objective needs to reach the same accuracy. The contrastive curve uses a bag-of-words text encoder. Radford et al., [figure 2](https://arxiv.org/pdf/2103.00020#page=3)."
4. `clip-fig13-shift.webp` (left panel only). Accuracy on seven natural shifts against ImageNet accuracy; CLIP's purple points lie far above the supervised curve, below y=x. Caption: "Compare the purple and blue curves at the same horizontal position. The dashed line is a model that loses nothing under shift. Radford et al., [figure 13, left](https://arxiv.org/pdf/2103.00020#page=15)."
5. `fang-fig1-robustness.webp` (legend restacked below the plot). Green points (CLIP trained on ImageNet images and captions) lie on the supervised ImageNet line; YFCC-trained CLIP and SimCLR sit toward the CLIP line. Caption: "Watch the green points. Training with language on ImageNet's images leaves them on the classification line. Fang et al., [Data Determines Distributional Robustness in CLIP](https://arxiv.org/pdf/2205.01397#page=2), figure 1."
6. `udandarao-fig2-frequency.webp` (LAION-400M classification panel; vertical axis, cropped out, is average zero-shot accuracy in percent; say so). Three CLIP models, accuracy against concept frequency on a log axis. Caption: "Each step along the horizontal axis is ten times as many examples of a concept. The vertical axis is zero-shot accuracy (%), averaged over concepts from 17 datasets, for models trained on LAION-400M. Udandarao et al., [No Zero-Shot Without Exponential Data](https://arxiv.org/pdf/2404.04125#page=5), figure 2, one panel, CC BY 4.0."
7. `cherti-fig1-compute.webp` (ImageNet panel, legend cropped out). ImageNet zero-shot error against total compute, log-log. Orange line and marks: OpenCLIP on LAION (triangle 80M, circle 400M, square 2B; larger marks mean more samples seen; darker means larger ViT). Blue line and stars: OpenAI CLIP on WIT. Caption: "Both lines are power laws with different slopes. Orange marks are OpenCLIP trained on LAION (triangles 80M, circles 400M, squares 2B pairs); blue stars are OpenAI's models. Cherti et al., [Reproducible Scaling Laws](https://arxiv.org/pdf/2212.07143#page=3), figure 1a, CC BY 4.0."

Licences (arXiv abstract pages): 2103.00020 and 2205.01397 arXiv non-exclusive (not open; reproduced with credit); 2404.04125 and 2212.07143 CC BY 4.0.

## 9. Sources to add, and what was not opened

Add to sources.json: frome13 (DeViSE), joulin16, li17 ngrams, virtex, icmlm, convirt, align, lit, cherti23, fang22, yuksekgonul23, sugarcrepe, winoground, udandarao24, liang22, materzynska22, uesaka25, nakada23. PDFs are in `library/papers/<id>/`.

Not opened: Mori et al. 1999 (the download failed), Quattoni 2007, Srivastava and Salakhutdinov 2012, the 2010-2013 ranking and CCA work, Lei Ba 2015, Elhoseiny 2013, Sohn and Oord (see infonce's sources), Zhang et al. 2023 (only via Uesaka), Uesaka's appendix proofs, Nakada's proofs. Goh et al.'s attack numbers. All history items so marked rest on R's account.
