---
title: "CLIP and its two towers"
part: 4
tier: full
status: published
tour: true
map-parent: infonce
question: "How can images and sentences share one classifier, without a fixed list of classes?"
essence: "CLIP scores an image and a caption by the scaled dot product of two separately computed unit vectors, and trains both encoders to pick the true partner in each row and column of the batch."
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
- optimum: The population optimum and its rank condition (main result)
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

## Left to other chapters

- infonce: the optimal score of one retrieval direction
- temperature: what the logit scale does to gradients
- zero-shot: prompt wording and averaging, transfer and scaling evidence, written words and the modality gap
- metrics: top-1 accuracy and recall at K
- noise: false negatives
- siglip: the sigmoid loss
- affinity: matching a teacher's softmaxes
- effective-batch: the loss when a batch is split
