# TinyCLIP

### clip

**Essence correction.** CLIP scores each image and caption by a scaled dot product of two separately computed unit vectors. On a finite product space with full support and independent marginal negatives, attaining the unrestricted symmetric population optimum requires the pointwise mutual information matrix to have rank at most $d+1$.

**Main result correction.** The score has rank at most $d$ and differs at that optimum from pointwise mutual information by one global constant. This necessary condition specifies no matrix approximation norm. Move the penalised linear expansion to the appendix. Its truncated singular value decomposition solves the first-order problem with a penalty on the product and no feature normalisation. See the pack, sections 4.1-4.3, and Uesaka et al., pp. 4 and 6.

**Transition.** Keep the two probabilities for cell $(3,1)$ in the pack. CLIP assigns that cell target zero in both directions. Ask what targets a second pair of towers could supply on the same batch. Radford et al., pp. 4-5, Figure 3.

### soft-labels

**Essence.** A teacher distribution specifies a logit difference for every pair of classes through $\log(p_i/p_j)=(v_i-v_j)/T$. Matching those probabilities determines the student's logits up to a common additive constant when both networks use the same temperature.

**Question.** Two teachers predict the same class with the same confidence. What can a student learn from the probabilities they assign to the other classes?

**Main result.** Fix $C$ aligned classes, finite teacher logits $v$, student logits $z$ and $T>0$. Write $p=\mathrm{softmax}(v/T)$ and $q=\mathrm{softmax}(z/T)$. The excess cross-entropy over $H(p)$ is $D_{\rm KL}(p\|q)$, so an unrestricted student minimises the loss exactly when all logit differences agree. For fixed logits as $T$ grows,
$T^2 D_{\rm KL}(p\|q)\to\|\tilde z-\tilde v\|^2/(2C)$,
where each tilde subtracts that vector's mean. Differentiate with respect to $z$ to obtain $(q-p)/T$. Expand each softmax around the uniform distribution and integrate along the segment from $v$ to $z$. The expansion is uniform on that fixed segment.

**Sections.**

1. **Introduction and history of model compression.** Begin with the cost of evaluating an ensemble. Follow the move from fitting its outputs by regression to Hinton, Vinyals and Dean's temperature parameter.
2. **Log odds under a change of temperature.** Compare $(5,2,0)$ and $(5,0,2)$ at temperatures 1 and 4. The two teachers reverse the odds of the alternatives while preserving the winning probability.
3. **Cross-entropy with a fixed teacher.** Use the equality condition for KL and the odds calculation to characterise every optimum. Explain what a restricted student can lose.
4. **Gradient scaling and centred logit regression.** Prove the limit. Combine the scaled soft loss with labelled cross-entropy at unit temperature and identify which gradient would otherwise vanish.
5. **Conditional distributions over incorrect classes.** Split KL into the binary divergence for the label versus the rest plus $1-p_y$ times the conditional divergence on the rest. Independent coefficients in decoupled distillation change this weighting.
6. **Evidence and limits of soft targets.** Hinton et al. report 146 versus 74 MNIST test errors for the smaller network without and with the auxiliary task at $T=20$. Ask which incorrect distinctions a confident teacher suppresses.

**Appendix.** Give the expansion remainder and a finite-temperature gradient table.

**Neighbours.** Cover `t-squared`, `decoupled` and the choice of outputs, features or relations in `families`. Leave feature alignment to `fitnets` and changing class lists to `affinity`.

**Sources.** Bishop, pp. 229-230, and Murphy, pp. 84-85 and 382, supply the softmax calculus. Hinton et al. (`hinton`, ledger `kd`), pp. 1-4, give the history, limiting gradient and MNIST comparison. Zhao et al. (`dkd`), pp. 3 and 5-6, give the KL decomposition, modified objective and CIFAR-100 controls.

**Open points.** The limit assumes fixed logits. A finite $T^2$ multiplier cannot equalise gradient norms across examples.

### affinity

**Essence.** Each image defines a distribution over the captions in its batch, and each caption defines one over the images. Matching both families of teacher distributions determines the student's score matrix up to one additive constant, even when the two models use different embedding widths.

**Question.** If the candidate classes change every batch, what can a smaller pair of encoders imitate, and which weights should initialise them?

**Main result.** For the same ordered batch of $B$ pairs, form $S_m=50U_mV_m^\top$ with unit rows for each model $m$. Let $P_m,R_m$ be its row and column softmaxes in image-by-text order. Average teacher-to-student cross-entropies over both directions and anchors. For a fixed teacher the student logit gradient is
$(P_s-P_t+R_s-R_t)/(2B)$.
Each excess loss is a nonnegative KL. For finite scores, zero excess requires and suffices for $S_s-S_t$ to be constant along every row and every column, hence constant on the whole grid. Apply the log-odds result twice. A narrower student may fail this condition. For $B=1$ the gradient vanishes. A common orthogonal transformation of both student towers preserves every score.

**Sections.**

1. **Introduction and history of image-text distillation.** Return to CLIP's off-diagonal cell. A second plausible caption gets zero target mass under the diagonal loss. Wu et al. use the teacher's conditional probabilities for both retrieval directions.
2. **Bidirectional cross-entropy and identifiability.** Work the cell under both models, differentiate and prove the result. Add a different constant to each row to show what one direction misses.
3. **Feature regression and cached teacher embeddings.** With hard CLIP supervision on CC3M+12M, CLIP-KD's ViT-T/16 reaches 34.2% ImageNet top-1 with feature regression versus 31.9% with distribution matching. MobileCLIP stores teacher embeddings and crop parameters. Recompute the probabilities after shuffling because the denominators change.
4. **Manual and automatic weight inheritance.** Trace a compatible checkpoint through leading image channels and selected text layers. For automatic selection use the coupled masks derived in `structured`. Distinguish the source of weights from the teacher supplying targets.
5. **Progressive compression and recovery.** In Algorithm 1 the original teacher supervises every stage. Start with the previous checkpoint, optimise masks and weights for 3,000 steps, compact, then continue distillation. On LAION the stages retain 75%, 50% and 25% of the original parameters over 6, 16 and 16 epochs. The cuts therefore remove a quarter, a third and a half of the preceding model, respectively.
6. **Controlled comparisons and limits.** Read ImageNet top-1 within each ablation. Affinity gives 55.5% versus 53.4% for hard targets. Adding cross-modal terms reaches 56.2%. In a separate comparison, accuracy rises from 37.8% without inheritance to 54.0% with manual selection and 54.9% with learned masks. At two total epochs, going through 50% before 25% gives 49.0% versus 47.0% directly. Equal epochs allow different compute.

**Appendix.** Compare replay costs and design a loss-by-initialisation experiment.

**Neighbours.** Cover `clip-kd`, `mobileclip`, `inheritance` and `stages`. Leave launch settings to `repository`.

**Sources.** `tiny`, pp. 3-5 and 7-8, gives the method and Tables 2-4 and 6. `tiny-supp`, pp. 1-2, Figure 7 and Table 10, gives the scale sweep and mixtures. `clipkd`, pp. 3-5, and `mobileclip`, pp. 3 and 6, test alternatives. Derive the finite-batch result here using Bishop, pp. 229-230, and Murphy, pp. 84-85.

**Open points.** Read the decreasing percentages under Algorithm 1 as fractions retained. Section 4.1 specifies the epoch counts. Equation 1 sums directions. Averaging halves the loss relative to a fixed mask penalty. Table 2's single-modality contrast differs from feature regression. The released integer stride keeps layers 0 through 8 when reducing 12 to 9 (`weight_inherit.py`, lines 81-86).

### structured

**Essence.** A binary gate on a hidden unit or attention head selects matching slices of adjacent linear maps. Removing those slices implements the gated function with smaller dense matrices, provided the residual width and each surviving head's width stay fixed.

**Question.** How can a student learn which weights to inherit under a shared parameter budget for two encoders?

**Main result.** With row inputs, elementwise activation $\phi$ and a binary mask retaining indices $J$, expand
$\phi(XW_1+b)\operatorname{diag}(m)W_2$
as a sum over hidden units. The surviving terms give exactly $\phi(XW_1[:,J]+b[J])W_2[J,:]$. Deleting one unit saves $2d$ weights and one bias at residual width $d$. Expand the attention output as a sum of independently computed heads followed by their output blocks. Removing one width-$d_h$ head deletes its query, key and value columns and matching output rows, saving $4dd_h$ weights before biases. Disable dropout for both comparisons. Equality holds with the masked network. Accuracy against the original remains an empirical question.

**Sections.**

1. **Introduction and history of pruning.** Start with Han et al.'s train, prune and retrain procedure. A scalar zero leaves the dense product's dimensions unchanged. Michel et al.'s head ablations suggest a unit of removal that changes them.
2. **Parameter counts and dense arithmetic.** At total attention width $d$ and intermediate width $f$, count $4d^2+2df$ projection weights and $2BN^2d$ additional attention multiply-accumulates. High cost alone gives no evidence of redundancy.
3. **Magnitude pruning and initialisation controls.** Rescale successive bias-free ReLU layers by $c$ and $1/c$ for $c>0$. The same function gives different magnitude rankings. Compare original and fresh initialisations under a fixed lottery ticket mask. TinyCLIP inherits trained values.
4. **Compaction of feed-forward layers and attention heads.** Prove both identities. Then trace a residual channel through all layers of one tower. Its shared mask must also cover normalisation and projections. Changing the normalisation width changes the statistics.
5. **Hard-concrete gates and expected parameter count.** For uniform $u$ in $(0,1)$, stretch $\sigma((\operatorname{logit}u+a)/b)$ to $[l,r]$ with $l<0<1<r$ and clip. For log parameter $a$ and temperature $b>0$, solving the positive-gate inequality gives $\sigma(a-b\log(-l/r))$. Sum survival probabilities over weights in both towers. Multiply only for independent gates.
6. **Learned masks and measured throughput.** Compare the retained image and text widths of 537 and 508 against 768 and 512. Table 9 averages head counts across layers, which explains the reported 9.3 heads. Use Michel et al.'s batch-size experiment to test whether fewer heads imply proportional speedups.

**Appendix.** Derive the diagonal curvature criterion and work a shared-gate count.

**Neighbours.** Cover `redundancy`, `magnitude`, `lottery` and `learned-masks`. Return the compact checkpoint to `affinity` for recovery and subsequent cuts.

**Sources.** Bishop, p. 269, motivates curvature. Murphy, p. 558, gives head layout. `han`, pp. 3-5, `lottery`, pp. 2 and 4, and `prunedheads`, pp. 3 and 6-7, give controls. `concrete`, pp. 4-6, derives gate probabilities. `tiny`, p. 4, and `tiny-supp`, pp. 1-2, give the masks and retained dimensions.

**Open points.** Define $p,q$ as expected and target fractions removed. Equation 7 uses $p-q$ and its square. The pooled code uses $\max(q-p,0)$ and its square (`train.py`, lines 260-287). A deterministic mask can miss the expected count.

### temperature

**Essence.** Multiplying fixed scores by $1/\tau>0$ preserves their order. The cross-entropy gradient depends both on this multiplier and on the probability mass remaining outside the winning class.

**Main result.** For $p=\mathrm{softmax}(s/\tau)$ and one-hot target $y$, differentiate the log normaliser to get $(p-y)/\tau$. With a unique correct winner and gap $\Delta>0$ to the runner-up, the gradient norm is $O(e^{-\Delta/\tau}/\tau)$ as $\tau$ decreases to zero. With a unique wrong winner its component grows as $1/\tau$. At high temperature the probabilities tend to uniform. Compare the first two possible labels for $(.8,.6,.1)$.

**Sections.** Temperature in contrastive learning. Score gaps and probability ratios. Gradient limits for correct and incorrect predictions. Fixed and learned scales. Transfer accuracy and calibration.

**Boundary.** Use SimCLR, pp. 2 and 7, Equation 1 and Table 5, and CLIP, p. 5, for learned scale. `soft-labels` varies both distributions. `affinity` uses inverse temperature 50, selected for an inherited ViT-40M/32 after one LAION epoch (`tiny-supp`, p. 1, Figure 7).

### representation

**Essence.** A choice of positive pairs specifies which variations a representation should suppress. Agreement between views alone admits a constant representation, so evaluating the encoder requires a separate test of what it retains.

**Main result.** Write $h=f(x)$ and $z=g(h)$. For conditionally independent, identically distributed views of one image $X$ with finite second moments, expected squared distance between their projections equals twice the expected trace of the conditional covariance. Independent images add $2\operatorname{tr}\operatorname{Cov}(E[z\mid X])$ by total covariance. Both distances vanish under constant output. A shared watermark can separate images without predicting the class. Fit a linear classifier on frozen $h$ and compare held-out accuracy with a probe on $z$.

**Sections.** Metric learning and triplet margins. Positive pairs and augmentation. Within-image and between-image variation. SimCLR batches and MoCo queues. DINO and collapse. Linear evaluation before and after projection.

**Boundary.** Use FaceNet, pp. 3-4, SimCLR, pp. 2-4 and 6, Figure 8, MoCo, pp. 2-4, and DINO, pp. 3-4 and 9. `infonce` derives the loss. A linear probe measures linear accessibility.

### fitnets

**Essence.** A student can predict an intermediate teacher activation through a learned regressor even when their channel counts differ. Fitting this regressor and the student prefix gives the full network an initialisation for output distillation.

**Main result.** Stack corresponding spatial sites as rows of student features $S$ and fixed teacher hints $H$. For widths $s,t$ choose an $s$ by $t$ adapter $A$. Differentiating $\|SA-H\|_F^2/2$ gives $(SA-H)A^\top$ at the guided layer. Train the prefix and adapter, discard the adapter, then optimise the whole student on labels and teacher outputs. At unequal resolutions specify which receptive fields correspond before comparing tensors.

**Sections.** Hint training for deep students. Spatial alignment and regression. Stage-wise optimisation. Activation maps and relational geometry. Contrastive representation distillation. Matched augmentations and training duration.

**Boundary.** Use FitNets, pp. 3-4, Equation 3 and Algorithm 1. Compare `transfer`, pp. 3-5, `rkd`, pp. 3-4, `crd`, pp. 3-4, and `patient`, pp. 4-7. The binary critic in `crd` differs from CLIP-KD's distribution loss. `affinity` matches cross-modal probabilities without an adapter.
