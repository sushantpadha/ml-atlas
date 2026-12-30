---
title: "SigLIP"
part: 4
tier: standard
status: reviewed
map-parent: clip
question: "Must every caption compete for one unit of probability?"
essence: "A sigmoid loss judges each pair independently with a shared bias."
graph-edges:
  needs: [clip, logistic]
  coveredBy: [clip]
  sameIdea:
    - { to: logistic, why: "SigLIP asks this yes or no question of every image and caption pair." }
  fixes:
    - { to: clip, why: "A pairwise sigmoid loss drops the global batch softmax so contrastive training decouples loss scaling from batch size.", source: siglip }
research:
  pack: false
  sources: [siglip]
---

## Topics

- problem: Memory cost of the softmax normaliser
- loss: One logistic regression per pair
- bias: The bias and the prior odds
- chunks: Evaluation in blocks
- evidence: Accuracy against batch size

## Old plan, to trim

**Core.** Softmax couples the scores in each row. Binary supervision lets each pair contribute separately, which allows blocks of scores to be discarded after use but exposes a large class imbalance.

**Form.** Heavy. Derive the bias baseline and trace two chunks.

**Math.** For labels z=+1 on diagonal and -1 elsewhere set a=scale*cosine+b. Sum softplus(-za) over pairs and divide by B. Derive (sigmoid(a)-indicator_positive)/B. With zero similarities and B>1 the best constant bias is -log(B-1). Distinguish that calculation from the paper's initialisation.

**Resources.** SigLIP pp. 3-4 secs. 3.2-3.3 for loss and exchange, p. 9 sec. 4.9 Table 4 for bias ablation.

**Figures.** Draw two devices exchanging text blocks and accumulating scalar sums.

**Boundaries.** Recall logistic regression. No global denominator is needed, but all B squared scores still cost work and pairs share parameters.
