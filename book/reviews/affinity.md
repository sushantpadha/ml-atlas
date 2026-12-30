PASS. Verified the Affinity mimicking draft against the source pack and the cached papers.

Compared the full style diff from `b7a09489` to `ce9aa79`. The revisions preserve the equations, figures, citations and section IDs. Restored the free-logit condition in the row-shift example and the image and text query distinction in the retrieval prose. The earlier loss review confirmed that the paper sums the two directions and the code averages them at the default weights. The released scripts use global candidates with gradients through the student gather. The code resets the student scale after the first step.

## Derivations and arithmetic

- Differentiating one log-sum-exp cross-entropy gives the student probability minus the teacher probability. Each cell belongs to one row and one column, so the two errors enter with weight `1/(2B)` each. The cosine derivative gains a factor of 50. The encoder update acts through the logit Jacobian and can move a cell against its own free-logit descent direction.
- Subtracting the mean teacher entropy gives the mean of the row and column KL divergences. Finite logits give positive probabilities. Equality of row log odds forces one offset per row, and equality of column log odds forces one per column. Since each row intersects each column, all offsets must coincide. In any matrix direction the second derivative averages directional variances under the student probabilities. It is nonnegative and vanishes only for a common shift.
- The worked example gives row and column cross-entropies of 0.875 and 0.582 nats. Their mean is 0.728, the teacher entropy floor is 0.408 and the excess is 0.320. The row-shift example holds the row probabilities fixed, changes the column-2 probability from 0.245 to 0.574 and leaves a 0.044-nat excess.
- The LAION-400M schedule takes 38 epochs. Its nominal retained fractions of 75%, 50% and 25% correspond to removing 1/4, 1/3 and 1/2 of each preceding model. Table 1 gives 94M, 63M and 32M parameters for the automatic checkpoints, and 90M and 59M for the manual checkpoints. Against 126M teacher parameters, the manual counts round to 71% and 47%.
- MobileCLIP Table 4d gives 4.1 hours with cached captions and online teachers and 1.3 hours with cached captions and embeddings. An assumed 100-hour preparation cost first pays back at epoch 36. The hypothetical raw embedding cache takes 110,592 bytes per example, or 1.42 decimal TB for 12.8M examples. Table 4c reports 1.9 TB for the full reinforced dataset and 0.9 TB for the original.

`checks/affinity.py` compares the gradient and directional curvature with autograd, checks the examples and arithmetic, and compares the generated example SVG byte for byte.

## Sources and gaps

Checked the cached TinyCLIP paper, sections 3.1 and 4.1, Tables 1 to 3 and 6, and Figure 6. Checked the supplement and the pinned TinyCLIP code against the source pack. Figure 6 measures zero-shot ImageNet top-1 accuracy against training GPU-days. The speedups compare staged distillation with full-size OpenCLIP trained from scratch. Table 6 instead compares one and two compression stages over the same number of epochs. The reported runs omit the teacher's pre-training cost. [TinyCLIP paper](https://arxiv.org/pdf/2309.12314) [Supplement](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Wu_TinyCLIP_CLIP_Distillation_ICCV_2023_supplemental.pdf) [TinyCLIP code](https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c)

Checked the cited cached PKT, ALBEF, DIME-FM v1, CLIP-KD and MobileCLIP passages for the history, loss comparisons and cache numbers. The pack leaves DistillVLM, other early work and CLIP-KD v1 unread. It also leaves CLIP-KD's training scripts and MobileCLIP's implementation unchecked. The TinyCLIP ablation checkpoints and the code revision behind the reported numbers are unverified. The paper gives 54.0% and 55.5% for apparently similar manual runs in Tables 3 and 2, respectively, without reconciling them. The model runs and their timing were not reproduced.

The chapter credits the TinyCLIP repository illustration and links to its MIT licence, which names software and associated documentation. The pack found no reuse licence for the five crops from the TinyCLIP, CLIP-KD and MobileCLIP PDFs and the TinyCLIP supplement. The owner still needs to decide on reuse. The softmax-grid SVG is original to the atlas.

Strict review (issue #9, 2026-12-30): repaired a formula that had lost its LaTeX commands and an answer that began with a stray "No". Defined the cross-space and contrastive objectives before the ablation table uses them.

Figure audit (issue #5 pilot):
- `tinyclip-fig2.svg`: original schematic replacing `tinyclip-fig2.webp` (Wu et al., 2023, TinyCLIP fig. 2, p. 3 — no reuse licence found in the PDF). Uses the TinyCLIP tour teal accent sparingly. No third-party artwork remains for this figure.
