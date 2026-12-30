---
title: "CLIP and its two towers"
part: 4
tier: full
status: reviewed
tour: true
map-parent: infonce
question: "How can images and sentences share a classifier?"
essence: "Each tower embeds its input. Rows and columns of the similarity matrix give two matching tasks."
graph-edges:
  needs: [temperature, vit, block]
  sameIdea:
    - { to: discriminative-generative, why: "CLIP learns which caption matches and never how an image comes about." }
    - { to: metric-learning, why: "CLIP learns one space for two kinds of input and uses the whole batch as strangers." }
    - { to: softmax, why: "Each candidate in the batch takes the place of a class." }
research:
  pack: true
  sources: [clip, uesaka-pmi, siglip, vit]
---

## Topics

- problem: The two-tower scoring problem
- history: Joint image-text models from 1999 to 2021
- towers: Encoders, projections and the score matrix
- loss: The symmetric contrastive loss and its gradient
- optimum: The population optimum and its rank condition
- targets: Hard targets in the two retrieval directions
- classification: Zero-shot classification under a uniform prior
- cost: Computational cost of the pairwise scores
- variants: Alternative objectives and training designs
- evidence: Transfer accuracy and scaling with compute
- shift: Robustness under natural distribution shift
- failures: Word order and attribute binding
- limits: Limits and open questions
- expansion: Appendix: First-order expansion for linear towers
- simplex: Appendix: The regular-simplex construction
- sharding: Appendix: Sharded computation of the loss
- bias: Appendix: Demographic probes

## Old plan, to trim

- **Essence.** CLIP scores each image and caption by a scaled dot product of two separately computed unit vectors. On a finite product space with full support and independent marginal negatives, attaining the unrestricted symmetric population optimum requires the pointwise mutual information matrix to have rank at most $d+1$.
- **Question.** How can images and sentences share one classifier, without a fixed list of classes?
- **Main result.** The score matrix has rank at most $d$ and differs at the unrestricted symmetric population optimum from pointwise mutual information by one global constant. This necessary rank condition specifies no approximation norm. In the noisy-caption example with $N$ concepts, the optimum needs $d$ of at least $N-1$, and a regular simplex attains it.
- **Sections.**
  1. Introduction and history: DeViSE, caption prediction, ConVIRT, and why the authors gave up generating captions.
  2. Two encoders and one score matrix.
  3. The symmetric contrastive loss and its gradient.
  4. The population optimum and its rank condition.
  5. Hard targets in the two retrieval directions. Use the off-diagonal cell $(3,1)$ to ask what probabilities a second pair of towers could supply.
  6. Zero-shot classification as maximum likelihood with a uniform prior.
  7. Evidence: transfer, scaling laws and compute.
  8. Robustness to distribution shift, and the controlled test that credits the data.
  9. Failures: word order and binding, rare concepts, written words, the modality gap.
  10. Variants: ALIGN, LiT, NegCLIP and SigLIP.
  11. Limits and open questions.
- **Appendix.** The first-order linear-tower expansion and its Eckart-Young step (product penalty, no feature normalisation), the simplex construction, sharded computation of the loss, and the bias probes.
- **Neighbours.** `infonce` owns the unrestricted optimum and the information bound, `zero-shot` the prompts, `noise` false negatives, and `siglip` the sigmoid loss.

Page numbers in the entries below are PDF pages as printed by `tools/sources.py page`. "Ours" marks a step or number computed for the plan, and "not opened" a source named from memory.

## Old frame lines that differ, to trim

**Essence correction.** CLIP scores each image and caption by a scaled dot product of two separately computed unit vectors. On a finite product space with full support and independent marginal negatives, attaining the unrestricted symmetric population optimum requires the pointwise mutual information matrix to have rank at most $d+1$.

**Main result correction.** The score has rank at most $d$ and differs at that optimum from pointwise mutual information by one global constant. This necessary condition specifies no matrix approximation norm. Move the penalised linear expansion to the appendix. Its truncated singular value decomposition solves the first-order problem with a penalty on the product and no feature normalisation. See the pack, sections 4.1-4.3, and Uesaka et al., pp. 4 and 6.

**Transition.** Keep the two probabilities for cell $(3,1)$ in the pack. CLIP assigns that cell target zero in both directions. Ask what targets a second pair of towers could supply on the same batch. Radford et al., pp. 4-5, Figure 3.
