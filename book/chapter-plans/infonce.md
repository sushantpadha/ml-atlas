---
title: "InfoNCE"
part: 4
tier: full
status: done
tour: true
map-parent: representation
question: "How can a batch supply a classification task?"
essence: "InfoNCE places the true partner of a query among K candidates and trains a score to identify its position by softmax cross-entropy. When the other candidates are independent draws from the marginal, the best score is the log ratio of the partner's probability given the query to its probability in general, plus any function of the query."
graph-edges:
  needs: [representation, softmax, cross-entropy]
  sameIdea:
    - { to: softmax, why: "InfoNCE is softmax cross-entropy whose classes are the candidates in one list and whose label is the position of the true partner, so the classes change with every list." }
  fixes:
    - { to: triplet, why: "One softmax over many candidates pushes each negative in proportion to its probability, so no rule has to search for the triplets that still give a gradient." }
research:
  pack: false
  sources: [cpc, nce, nca, npair, jozefowicz, instdisc, tschannen, poole, moco, ash, simclr, clip, siglip, debiased, supcon, byol, simsiam, barlow, mcallester, song-ermon, arora-contrastive, wang-isola, saunshi]
---

## Topics

- origins: Contrastive predictive coding and its precedents
- index: The position as a class label
- ratio: The optimal score (main result)
- sampler: Changing the negative distribution
- length: Gain over uniform guessing
- scores: What an encoder can represent
- variants: Choices of positives and negatives
- evidence: Contrastive accuracy and downstream accuracy
- limits: Limits and open questions

## Left to other chapters

- infonce-bound: what the loss certifies about mutual information
- temperature: how the temperature changes the gradient
- simclr: augmented views and negatives from the batch
- moco: a queue of keys as negatives
- clip: the optimum of the two-direction loss
- siglip: the sigmoid loss and its class prior
- noise: false negatives and the corrected sampler
- dino: methods without negatives
