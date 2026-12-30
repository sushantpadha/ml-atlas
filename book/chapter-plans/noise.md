---
title: "Web pairs and false negatives"
part: 4
tier: full
status: reviewed
tour: true
map-parent: clip
question: "What if another caption also fits?"
essence: "A diagonal target penalises plausible off-diagonal pairs, even when their meaning agrees."
graph-edges:
  needs: [clip]
  coveredBy: [infonce, clip]
research:
  pack: false
  sources: [clip, debiased]
---

## Topics

- problem: Errors in web labels
- push: Gradients on unmarked positives
- supcon: Supervised contrastive targets
- audit: Repeated images and their captions
- rate: False negatives in a class model

## Appendix

- debiasing: Debiasing the negative sampler

## Old plan, to trim

**Core.** Web pairing can attach an irrelevant caption or leave a second valid caption unmarked. In the latter case the diagonal loss actively pushes down a good match, especially when it scores highly.

**Form.** Heavy. Audit a duplicate and compare two target conventions.

**Math.** For row probabilities p, an unmarked j has logit derivative p_j. With m marked positives uniform CE gives p_j-1/m on them. Differentiate negative log total positive mass to get p_j-p_j/sum_positive(p) there. Compare their demands when two positives have unequal scores.

**Resources.** CLIP p. 3 sec. 2.2 for collection. Debiased p. 3 sec. 3.1 Eqs. 2-3 for same-class contamination. Derive the two multi-positive alternatives here.

**Figures.** Draw a repeated-image row under the three gradients.

**Boundaries.** Use metrics for relevance. A semantic collision need not share an ID. The latent-class model gives no web noise rate.
