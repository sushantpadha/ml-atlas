---
title: "Vision Transformer"
part: 3
tier: full
status: reviewed
tour: true
map-parent: block
question: "How can a transformer classify an image?"
essence: "ViT projects image patches into tokens, runs transformer blocks and uses a readout token or pooled features for classification."
graph-edges:
  needs: [block, embeddings, positions]
  replaced:
    - { to: convolution, why: "Patch embeddings with global self-attention replace local spatial convolutions for large-scale visual pretraining.", source: vit }
research:
  pack: true
  sources: [vit, clip, tiny, bishop, nonlocal, bello19, ramachandran19, cordonnier-conv, convstem, howtotrainvit, li-patchconv, deit, convit, swin, convnext, convnets-scale]
---

## Topics

- borrow: Image tokenisation and the encoder
- shapes: Patch projection and encoder cost
- reader: Class-token readout and image embeddings
- habits: Locality and translation equivariance
- attention-convolution: Convolution as a limit of self-attention
- resize: Position information and image resolution
- evidence: Data, training recipes and architectural alternatives
- limits: Limits of the comparisons
- finite-scores: Appendix: Error and exactness at finite scores
- patch-convolution: Appendix: Convolution on patch tokens
- permutation: Appendix: Relabelling a patch grid

## Old plan, to trim

**Essence.** Cut an image into patches, treat them as tokens, and an ordinary transformer encoder becomes an image classifier. It assumes far less about images than a convolution, and data, augmentation or a teacher must supply what the assumption did.

**Question.** What does a convolutional network know about images in advance, and what does it cost to learn that instead?

**Main result.** Cordonnier et al., theorem 1: multi-head self-attention with $K^2$ heads and suitable relative position encodings of dimension at least 3 can approximate any $K\times K$ convolution to any accuracy, for up to $\min(d_h,d_{\text{out}})$ output channels. Proof idea: each head concentrates on one offset through a quadratic position score, and its value and output matrices hold the kernel weights for that offset. So, in that setting, attention contains convolution. The difference lies in what training prefers from finite data, which suggests, without proving it, a gap that shrinks as data grows.

**Sections.**
1. Introduction and history: attention inside CNNs, attention on pixels, then ViT.
2. Locality and weight sharing: what convolution fixes, and translation equivariance.
3. Patches as tokens: $N=HW/P^2$. Halving $P$ gives 4 times the tokens and 16 times the attention scores, though total arithmetic for ViT-B grows about 4.5 times from $P=16$ to $P=8$.
4. The Vision Transformer: shapes, class token or mean pooling, parameter count.
5. Attention can express convolution: the main result.
6. Inductive bias and sample size: the prediction, then ViT's data experiment.
7. Replacing data by augmentation and regularisation: DeiT and Steiner et al. weaken the claim that ViT needs hundreds of millions of images.
8. Position and resolution: learned two-dimensional structure and interpolation.
9. Hierarchical and hybrid variants: Swin, convolutional stems, ConvNeXt.
10. Evidence at equal compute: ConvNets match ViTs in one large study. Limits.

**Appendix.** Proof details, resizing arithmetic, attention maps, class token ablation.

**Neighbours.** Covers DeiT's training recipe. The page `deit` keeps the distillation token, since it depends on Part 5. `block` owns the encoder, `positions` the encodings, `embeddings` the patch projection as an input map. `convolution` owns the operation. `clip` and `dino` own other training signals.

**Sources.**
- Murphy, PDF pp. 561-563, secs. 15.5.5-15.5.6: comparison and ViT. Chapter 14 for CNNs. Bishop, sec. 5.5.6: weight sharing.
- `vit` pp. 3-4, sec. 3.1: model and bias. Pp. 6-8, secs. 4.3-4.5: data, compute, inspection. Pp. 17-18: pooling and position ablations.
- `cordonnier-conv` pp. 3-5, theorem 1 and proof; p. 7, table 1: CIFAR-10.
- `deit` pp. 9 and 15: results and ablations. `howtotrainvit` pp. 5-7.
- `convnext`; `convnets-scale` pp. 1-3: the challenge.

**Packed.** `.sources/packs/vit.md` settles the open points, and `vit-check.py` beside it reproduces the numbers.
- With $K^2$ heads the theorem holds only in the limit. Finite position-only scores give every pixel some weight, so $K^2$ heads cannot realise every kernel exactly, and $K^2+1$ heads can. This is our argument, checked by the coordinator.
- No published patch version was confirmed. Li et al. (2021) prove one for heads as wide as the token, and a search result says the paper was withdrawn from ICLR 2022. Present it with that caution or leave it out.
- The same fixed permutation of patches in training and test leaves ViT's distribution of predictions unchanged. It shows how little ViT assumes about images.

## Old frame lines that differ, to trim

**Main result.** Cordonnier et al., theorem 1: multi-head self-attention with $K^2$ heads and suitable relative position encodings of dimension at least 3 can express any $K\times K$ convolution, for up to $\min(d_h,d_{\text{out}})$ output channels. Proof idea: each head concentrates on one offset through a quadratic position score, and its value and output matrices hold the kernel weights for that offset. So, in that setting, attention contains convolution. The difference lies in what training prefers from finite data, and this predicts a gap that shrinks as data grows.
3. Patches as tokens: $N=HW/P^2$. Halving $P$ gives 4 times the tokens and 16 times the attention scores.

**Open points.**
- Theorem 1 assumes relative encodings on pixels. ViT adds absolute embeddings to patches. Look for a version covering patches before applying it to ViT.
- Softmax reaches a one-offset head only in a limit. Check how the proof handles exactness.
- ViT's dataset comparison also changes labels and schedule. The JFT subset experiment (sec. 4.3) is cleaner.
- JFT-300M is private, so the key experiment cannot be repeated outside Google.
- "Attention sees globally, so it is better" is not supported by these results.
