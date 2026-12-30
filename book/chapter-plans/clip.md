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

## Appendix

- expansion: First-order expansion for linear towers
- simplex: The regular-simplex construction
- sharding: Sharded computation of the loss
- bias: Demographic probes

## Old frame lines that differ, to trim

**Essence correction.** CLIP scores each image and caption by a scaled dot product of two separately computed unit vectors. On a finite product space with full support and independent marginal negatives, attaining the unrestricted symmetric population optimum requires the pointwise mutual information matrix to have rank at most $d+1$.

**Main result correction.** The score has rank at most $d$ and differs at that optimum from pointwise mutual information by one global constant. This necessary condition specifies no matrix approximation norm. Move the penalised linear expansion to the appendix. Its truncated singular value decomposition solves the first-order problem with a penalty on the product and no feature normalisation. See the pack, sections 4.1-4.3, and Uesaka et al., pp. 4 and 6.

**Transition.** Keep the two probabilities for cell $(3,1)$ in the pack. CLIP assigns that cell target zero in both directions. Ask what targets a second pair of towers could supply on the same batch. Radford et al., pp. 4-5, Figure 3.

## Left to other chapters

- infonce: the optimal score of one retrieval direction
- temperature: what the logit scale does to gradients
- zero-shot: prompt wording, averaging and transfer evidence
- metrics: top-1 accuracy and recall at K
- noise: false negatives
- siglip: the sigmoid loss
- affinity: matching a teacher's softmaxes
- effective-batch: the loss when a batch is split
