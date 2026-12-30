# InfoNCE pack

Part A is applied to the chapter. Place part B by its headings, since line numbers have moved.

## B. New passages

### B1. Testing the list length (2). Section `length`, after line 179.

**Direct test: [Poole et al. (2019), fig. 3](https://arxiv.org/pdf/1905.06922#page=7)**, missed by the finding. 20-dimensional correlated Gaussians, exact optimal critic (no training), true MI from about 1 to 8 nats, batch 8, 16, 64, 128, 256, 512. InfoNCE bias (estimate − truth) is negative, grows with MI and shrinks with every increase in batch. At MI = 8, read by eye (±0.3): batch 64 about −3.9, 128 −3.3, 256 −2.7, 512 −2.2; 8 and 16 are off scale. The ceiling alone forces at least I − log K: 3.8, 3.1, 2.5, 1.8. So at small K the optimum sits near log K; at 512 about 0.4 nat is lost beyond the ceiling, which is the first gap in (6). Its variance stays low. Says: the prediction agrees.

Figure: `figures/infonce/bias-batch.webp`. Alt: `Grid of bias, variance and error against mutual information; InfoNCE bias shrinks as batch size grows.` Caption: `Look at the top row, InfoNCE column: with the optimal critic the estimate still falls short, less so for larger batches. Poole et al., [On Variational Bounds of Mutual Information](https://arxiv.org/pdf/1905.06922#page=7), fig. 3, p. 7.` arXiv non-exclusive licence.

**Ceiling only:** fig. 2 (p. 6) fixes batch 64 and steps true MI 2→10; InfoNCE saturates near log 64 ≈ 4.16.

**Downstream accuracy** (a different quantity; (6) says nothing about it):
- [He et al. (2020), fig. 3, p. 5](https://arxiv.org/pdf/1911.05722#page=5). ImageNet linear top-1, ResNet-50, only the mechanism and K (negatives; our list is K+1) vary.

| K | 256 | 512 | 1024 | 4096 | 16384 | 65536 |
|---|---|---|---|---|---|---|
| end-to-end | 54.9 | 56.3 | 57.3 | | | |
| memory bank | 50.0 | 52.0 | 54.1 | 56.5 | 57.8 | 58.0 |
| MoCo | 54.7 | 56.4 | 57.5 | 59.0 | 60.4 | 60.6 |

End-to-end has K−1 negatives. Gains flatten: +0.2 from 16,384 to 65,536. Figure: `figures/infonce/moco-negatives.webp`, alt `Accuracy rises with the number of negatives and flattens.` Caption: `Compare the slopes at small and large K. He et al., [Momentum Contrast](https://arxiv.org/pdf/1911.05722#page=5), fig. 3, p. 5.` arXiv non-exclusive licence.

- [Ash et al. (2021), fig. 3, p. 8](https://arxiv.org/pdf/2106.09943#page=8). Wiki-3029 sentences, bag-of-words encoder, batch 1000, negatives sampled separately from batch size (p. 7), logistic NCE loss, mean-classifier accuracy, 5 runs. Accuracy rises fast to about k = 50, then decays slowly; best k rises slowly with the number of classes. Removing same-class negatives helps (1.5 points at 200 classes, k = 1000) and flattens the decay. Against: CIFAR-10 and SVHN results are mixed, with augmentation pairs improving with k (pp. 9-10).
- Their fig. 2 (p. 6), 40 classes: an encoder that merges classes in pairs wins on contrastive loss at very small and very large k, though the other is better downstream. A clean counterexample.

### B2. Methods for the table (3), after line 235.

| Method | Partner of one query | Candidates per decision |
|---|---|---|
| Debiased (Chuang et al. 2020) | Another view | Positive plus N unlabelled samples, with M extra positives to subtract same-class mass |
| SupCon (Khosla et al. 2020) | Every view with the same label | 2B−1; one log term per positive, averaged |
| BYOL (Grill et al. 2020) | Momentum encoder's output for another view | None: regression, no negatives |
| SimSiam (Chen and He 2020) | Other view, gradient stopped | None |
| Barlow Twins (Zbontar et al. 2021) | Other view | None: drives the cross-correlation of the two embeddings to identity |

- [Debiased, pp. 3-4](https://arxiv.org/pdf/2007.00224#page=4): a draw from the data shares the anchor's class with probability τ⁺ (uniform latent classes), so p = τ⁺p⁺ + (1−τ⁺)p⁻. Replace the negative sum by N·g, g = max{(1/(1−τ⁺))(mean over N samples of e^{f(x)ᵀf(u)} − τ⁺ · mean over M positives of e^{f(x)ᵀf(v)}), e^{−1/t}} (eqs. 7-8). Cost: τ⁺ is assumed or estimated.
- [SupCon, p. 5](https://arxiv.org/pdf/2004.11362#page=5): L = Σ_i (−1/|P(i)|) Σ_{p∈P(i)} log[e^{z_i·z_p/τ} / Σ_{a≠i} e^{z_i·z_a/τ}]. Averaging outside the log gave 78.7% ImageNet top-1 against 67.4% inside (ResNet-50, batch 6144). Needs labels, so it is no estimate of the pair density ratio (our remark).
- [BYOL](https://arxiv.org/pdf/2006.07733#page=8): 74.3% linear top-1 with ResNet-50 (p. 1); accuracy stable for batch 256-4096 while SimCLR degrades (fig. 3a). [SimSiam](https://arxiv.org/pdf/2011.10566#page=1): the stop-gradient is what prevents collapse to a constant. [Barlow Twins](https://arxiv.org/pdf/2103.03230#page=1).
- Say: without a candidate list, none of (2)-(6) applies.

### B3. Precedents (4), section `origins`.
- [Goldberger et al. (2004), NCA, eq. 1](https://proceedings.neurips.cc/paper/2004/file/42fe880812925e520249e808937738d2-Paper.pdf#page=2): p_ij = softmax over −‖Ax_i − Ax_j‖² for j≠i; maximises the expected number of points with a same-class neighbour, Σ_i Σ_{j∈C_i} p_ij. Same softmax over examples; sum of probabilities, not log loss. (URL resolves; text read from `library/papers/nca/`.)
- [Wu et al., instance discrimination, arXiv May 2018](https://arxiv.org/pdf/1805.01978#page=3): each image is its own class; softmax of v_jᵀv/τ on unit vectors from a memory bank (eq. 2), trained through a binary NCE approximation (p. 4). Before CPC's July 2018 preprint.

### B4. Limits and open questions (3). New section before `questions`.
- **A short list limits what is measured**: (5), B1.
- **No estimator escapes sample size.** [McAllester and Stratos (2020), theorem 1.1](https://arxiv.org/pdf/1811.04251#page=2): a distribution-free lower bound on MI from N iid samples that holds with probability ≥0.99 for every distribution is, for N ≥ 50 and with probability ≥0.96, at most 2 ln N + 5. N is samples, not list length.
- **Uncapped rivals pay in variance.** [Song and Ermon (2020), theorem 2](https://arxiv.org/pdf/1910.06222#page=5): even with the true ratio, the n-sample partition average in NWJ/MINE has variance ≥ (e^{KL}−1)/n; InfoNCE has low variance but needs n ≥ e^{KL} for small bias.
- **Information is not representation quality.** [Tschannen et al.](https://arxiv.org/pdf/1907.13625#page=6): fig. 3, an MLP critic gets a higher NWJ estimate yet worse linear accuracy than bilinear or separable ones (InfoNCE near its cap for all three). Encoder and critic architecture carry much of the effect.
- **More negatives can hurt.** [Arora et al. (2019), section 6.2](https://arxiv.org/pdf/1902.09229#page=6) give examples under a latent-class model (class collisions); Ash, B1.
- **What the loss asks geometrically.** [Wang and Isola (2020), theorem 1](https://arxiv.org/pdf/2005.10242#page=6): unit-norm features, M negatives: L − log M → −E_pos f(x)ᵀf(y)/τ + E_x log E_{x⁻} e^{f(x⁻)ᵀf(x)/τ}, deviation O(M^{−1/2}). First term is minimised by perfect alignment, second by a uniform distribution, when such encoders exist. Optimising the two terms directly gave 81.15% against 80.46% on STL-10 (table 1, p. 8).
- **Open:** why contrastive features transfer, given that the MI account does not; how to choose the sampler when same-class negatives are unknown; why methods without negatives avoid collapse.
