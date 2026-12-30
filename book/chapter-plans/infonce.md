---
title: "InfoNCE"
part: 4
tier: full
status: done
tour: true
map-parent: representation
question: "How can a batch supply a classification task?"
essence: "Ask which candidate came paired with the query and train on the index of that candidate."
graph-edges:
  needs: [representation, softmax, cross-entropy]
  sameIdea:
    - { to: softmax, why: "The other examples of the batch are the wrong classes." }
research:
  pack: false
  sources: [cpc, nce, nca, npair, jozefowicz, instdisc, tschannen, poole, moco, ash, simclr, clip, siglip, debiased, supcon, byol, simsiam, barlow, mcallester, song-ermon, arora-contrastive, wang-isola, saunshi]
---

## Topics

- origins: Contrastive predictive coding and its precedents
- index: The position as a class label
- ratio: The optimal score
- sampler: Changing the negative distribution
- length: Gain over uniform guessing
- scores: What an encoder can represent
- variants: Choices of positives and negatives
- evidence: Contrastive accuracy and downstream accuracy
- limits: Limits and open questions

## Old plan, to trim

**Core.** A labelled class vocabulary is unnecessary when we know which candidate accompanied a query. Randomise its position and the index becomes a classification target. The optimal score discounts candidates that occur often anyway.

**Form.** Heavy. Work a three-way row, then derive the Bayes rule.

**Math.** Recall cross-entropy as expected negative log probability. For one uniform positive slot drawn conditionally on x and K-1 independent marginal draws, divide each slot likelihood by the product of marginals on their support. Normalise p(y|x)/p(y) across slots. Set exp(s) proportional to this ratio and derive logsumexp(s)-s_positive. Equal scores cost log K.

**Resources.** CPC pp. 3-4 sec. 2.3 Eqs. 4-5 for sampling and posterior. MoCo p. 2 Eq. 1 for dot-product scores.

**Figures.** Draw the posterior for ratios 6, 2, 1 beside the uniform row.

**Boundaries.** Use softmax. Leave false matches to noise. The density ratio argument depends on the sampler and does not make a finite encoder optimal.
