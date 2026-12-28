# Chapter spine

Read batches in order. Part 8 uses short previews of Part 5 so the project can start before the general theory. The graph still sets the student's reading order. Keep the three starter tasks unsolved, including in hints, checks and figures.

Page numbers count PDF sheets starting at 1. Each paper ID below names an opened copy at `.sources/<id>/paper.pdf` in the main checkout. The links identify the versions to recover in a fresh checkout. Use ledger IDs `kd` for hinton and `transformer` for attention. All drawings below are original, computed or schematic. Cited paper figures supply evidence or notation only.

## Part 4. Contrastive learning

Use [SimCLR](https://arxiv.org/pdf/2002.05709), [FaceNet](https://arxiv.org/pdf/1503.03832), [CPC](https://arxiv.org/pdf/1807.03748), [MoCo](https://arxiv.org/pdf/1911.05722), [CLIP](https://arxiv.org/pdf/2103.00020), [SCAN](https://arxiv.org/pdf/1803.08024), [debiased](https://arxiv.org/pdf/2007.00224), [SigLIP](https://arxiv.org/pdf/2303.15343) and [LLaVA](https://arxiv.org/pdf/2304.08485).

### Batch 1. What counts as a match?

### representation

**Core.** Two photos of one object differ in ways that need not matter for recognition. Pairing views rewards shared cues, but the easiest shared cue can be a watermark. Measure what survives with a frozen encoder.

**Form.** Heavy. Compare two choices of views and a linear probe.

**Math.** Define h=f(x), z=g(h). Under independent transforms given x, compare expected within-image squared distance with the independent-image value. A constant z gives zero for both. Fit only Wh+b on labelled training examples and evaluate on held-out images.

**Resources.** SimCLR pp. 2-3 sec. 2.1 and linear evaluation protocol for h versus z, p. 6 sec. 4.2 Fig. 8 for the head ablation.

**Figures.** Draw four points grouped by colour or shape under two pairing rules.

**Boundaries.** Recall dot products and explain augmentation in one sentence. Leave the loss to infonce. A probe tests linear accessibility only.

### triplet

**Core.** A nearest neighbour can win by an arbitrarily narrow gap. Requiring a margin gives a training signal until the positive wins by enough, so sampling decides how often learning occurs.

**Form.** Light. Work one active and one inactive triplet.

**Math.** For anchor a define Dp and Dn as squared distances to positive p and negative n. Expand max(0,Dp-Dn+m) for m>0 on unit vectors into max(0,2a dot (n-p)+m). Semi-hard means Dp<Dn<Dp+m. Show the zero gradient outside the hinge.

**Resources.** FaceNet pp. 3-4 secs. 3.1-3.2 Eqs. 1-4 for the constraint and mining rule.

**Figures.** Plot loss against Dn with Dp=.4 and m=.2, marking both breakpoints of the semi-hard region.

**Boundaries.** Recall the SVM hinge. Metric-learning covers neighbours. Squared and ordinary distance margins differ.

### infonce

**Core.** A labelled class vocabulary is unnecessary when we know which candidate accompanied a query. Randomise its position and the index becomes a classification target. The optimal score discounts candidates that occur often anyway.

**Form.** Heavy. Work a three-way row, then derive the Bayes rule.

**Math.** Recall cross-entropy as expected negative log probability. For one uniform positive slot drawn conditionally on x and K-1 independent marginal draws, divide each slot likelihood by the product of marginals on their support. Normalise p(y|x)/p(y) across slots. Set exp(s) proportional to this ratio and derive logsumexp(s)-s_positive. Equal scores cost log K.

**Resources.** CPC pp. 3-4 sec. 2.3 Eqs. 4-5 for sampling and posterior. MoCo p. 2 Eq. 1 for dot-product scores.

**Figures.** Draw the posterior for ratios 6, 2, 1 beside the uniform row.

**Boundaries.** Use softmax. Leave false matches to noise. The density ratio argument depends on the sampler and does not make a finite encoder optimal.

### temperature

**Core.** The best match stays first as the temperature falls, yet an error becomes more expensive. The score gradient combines probability concentration with an explicit inverse temperature, so a clear win and a clear loss react differently.

**Form.** Light. Derive both limits and tabulate two rows.

**Math.** For fixed scores s and tau>0, p=softmax(s/tau). Differentiate logsumexp to get (p-y)/tau. For a unique winner the correct gradient decays exponentially up to the inverse factor as tau approaches zero, while a wrong winner's component grows as 1/tau. At large tau, p tends to uniform.

**Resources.** SimCLR p. 2 Eq. 1 and p. 7 Table 5 for scale and transfer. CLIP p. 5 sec. 2.5 for learned temperature.

**Figures.** Plot gradient norms for scores (.8,.6,.1) with either of the first two targets, tau=.02 to 1.

**Boundaries.** Recall infonce. Keep two softened distributions for t-squared. A positive scale preserves ranks, not calibration.

### simclr

**Core.** A model can match two crops by their colour statistics. Randomising colour independently makes that shortcut less reliable, and the choice of transforms becomes part of the supervision.

**Form.** Heavy. Walk through a three-image batch and read the augmentation ablation.

**Math.** For B distinct images sample two views each. Unit-normalise projected features, mask the self score and apply infonce to each ordered anchor with its sibling as target. Average 2B terms with 2B-1 candidates each. At B=1 the loss vanishes.

**Resources.** SimCLR pp. 2-3 Eq. 1 and Algorithm 1 for pairing, p. 4 sec. 3.1 Fig. 5 for joint transformations, p. 6 Fig. 8 for probe placement.

**Figures.** Draw a 6 by 6 mask with separate self and sibling marks.

**Boundaries.** Recall random augmentation and representation. MoCo changes the candidate pool. Removing the diagonal here would remove the positive in CLIP.

### moco

**Core.** A large candidate set normally requires encoding many images per update. A queue reuses old keys, and a slowly changing key encoder limits how much their coordinates drift.

**Form.** Heavy. Trace two updates and account for memory and age.

**Math.** With unit queries and detached keys use one current positive and K queued negatives. Update key parameters by m times old plus (1-m) times query parameters, 0<=m<1. Unroll to geometric weights. For K divisible by global batch B, replace B keys per step and retain K/B batches in Kd numbers.

**Resources.** MoCo pp. 2-4 secs. 3.1-3.3 Eqs. 1-2 and Algorithm 1 for update order and shuffled batch normalisation, p. 5 Fig. 3 for K.

**Figures.** Draw an eight-slot FIFO with B=2 and age labels before and after insertion.

**Boundaries.** Recall exponential averaging. Contrast SimCLR's live keys. Updating parameters never refreshes stored vectors.

### Batch 2. Language as supervision

### clip

**Core.** A caption can describe several attributes without a fixed class list. Two encoders can score every pairing after one pass per input, and training in both directions asks each modality to distinguish its alternatives.

**Form.** Heavy. Trace the towers, work a non-symmetric matrix and cost the comparison.

**Math.** Project pooled image and end-of-text features to common width d and normalise nonzero rows U,V. Form S=exp(t)UV^T in O(B^2 d). Average the two mean diagonal cross-entropies on S and its transpose. Derive dL/dS=(rowsoftmax(S)+colsoftmax(S)-2I)/(2B).

**Resources.** CLIP pp. 4-5 secs. 2.3-2.5 and Fig. 3 for pooling, projections, learned scale and axes.

**Figures.** Draw three pairs feeding one grid. Label one cell with its two different probabilities.

**Boundaries.** Recall ViT and block pooling choices. Unlike SimCLR the diagonal is the target. Transpose before normalising.

### zero-shot

**Core.** A new category usually needs fitted weights. A text encoder can supply that weight immediately, and a description can disambiguate a class name such as boxer.

**Form.** Heavy. Build a two-class classifier, then change one prompt.

**Math.** For C classes average unit template embeddings per class and normalise each nonzero mean to form C by d weights W. Score unit image rows by UW^T/tau. Prove equivalence to a bias-free linear head and show how adding a class changes probabilities even when old logits stay fixed.

**Resources.** CLIP p. 6 sec. 3.1.2 for cached weights and pp. 7-8 sec. 3.1.4 for prompt ensembles. Specify the averaging convention in the example.

**Figures.** Draw two prompt vectors, their mean and its unit direction for each class.

**Boundaries.** Leave CIFAR to a1. Zero-shot excludes fitting on target labels. Choosing templates on test scores leaks labels.

### metrics

**Core.** A class prediction has one reference index, while a retrieved caption can be one of several valid answers. Counting queries with a hit makes the retrieval direction and gallery part of the result.

**Form.** Light. Score one rectangular gallery by hand.

**Math.** Define top-1 as mean indicator of correct argmax. For nonempty relevance sets Rq average the indicator that min rank over Rq is at most K, using one-based ranks and a fixed tie rule. Reverse the relation and recompute over captions. State gallery size, split and averaging unit.

**Resources.** SCAN p. 9 sec. 4 and sec. 4.1 for the hit convention and splits, p. 10 Table 1 for directions. CLIP p. 7 Table 1 for classification.

**Figures.** Draw two images and five ranked captions with unequal reference counts.

**Boundaries.** Recall held-out evaluation. Data preserves IDs. One of five valid hits gives success here, not fractional set recall.

### noise

**Core.** Web pairing can attach an irrelevant caption or leave a second valid caption unmarked. In the latter case the diagonal loss actively pushes down a good match, especially when it scores highly.

**Form.** Heavy. Audit a duplicate and compare two target conventions.

**Math.** For row probabilities p, an unmarked j has logit derivative p_j. With m marked positives uniform CE gives p_j-1/m on them. Differentiate negative log total positive mass to get p_j-p_j/sum_positive(p) there. Compare their demands when two positives have unequal scores.

**Resources.** CLIP p. 3 sec. 2.2 for collection. Debiased p. 3 sec. 3.1 Eqs. 2-3 for same-class contamination. Derive the two multi-positive alternatives here.

**Figures.** Draw a repeated-image row under the three gradients.

**Boundaries.** Use metrics for relevance. A semantic collision need not share an ID. The latent-class model gives no web noise rate.

### siglip

**Core.** Softmax couples the scores in each row. Binary supervision lets each pair contribute separately, which allows blocks of scores to be discarded after use but exposes a large class imbalance.

**Form.** Heavy. Derive the bias baseline and trace two chunks.

**Math.** For labels z=+1 on diagonal and -1 elsewhere set a=scale*cosine+b. Sum softplus(-za) over pairs and divide by B. Derive (sigmoid(a)-indicator_positive)/B. With zero similarities and B>1 the best constant bias is -log(B-1). Distinguish that calculation from the paper's initialisation.

**Resources.** SigLIP pp. 3-4 secs. 3.2-3.3 for loss and exchange, p. 9 sec. 4.9 Table 4 for bias ablation.

**Figures.** Draw two devices exchanging text blocks and accumulating scalar sums.

**Boundaries.** Recall logistic regression. No global denominator is needed, but all B squared scores still cost work and pairs share parameters.

### vlm

**Core.** A retrieval score can select a sentence but cannot generate a missing one. Projecting patch features into the decoder's input space lets each answer token depend on local visual evidence and earlier words.

**Form.** Heavy. Follow the original LLaVA connector and both training stages.

**Math.** Map N by d_v visual features through a d_v by d matrix in row notation. Insert the N vectors into the prompt. Factor answer likelihood into causal conditionals and sum negative log probabilities on answer positions. Trace gradients with only the projection trainable, then with the language model trainable too.

**Resources.** LLaVA pp. 4-5 secs. 4.1-4.2 Eqs. 1-3 for the projection, dialogue layout and training schedule.

**Figures.** Draw an image, two prompt tokens and two answer tokens with separate attention and loss masks.

**Boundaries.** Recall GPT shifting. CLIP supplies the vision backbone. A pooled similarity scalar cannot substitute for the patch sequence.

