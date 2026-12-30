---
title: "MobileCLIP"
part: 5
tier: standard
status: reviewed
map-parent: affinity
question: "Can we move some teacher work out of the training loop?"
essence: "Store teacher outputs and extra captions with the training data for reuse."
graph-edges:
  needs: [clip, affinity]
  coveredBy: [affinity]
research:
  pack: false
  sources: [mobileclip]
---

## Topics

- problem: The cost of an online teacher
- cache: Storing and replaying teacher embeddings
- breakeven: Break-even and storage

## Old plan, to trim

**Core.** Repeated teacher inference can dominate student training. Storing caption variants and teacher features with reproducible views moves that work offline, at the cost of storage and a finite set of views.

**Form.** Heavy. Trace cache construction, replay and a break-even calculation.

**Math.** Store transform parameters and corresponding teacher embeddings per image variant plus caption embeddings. Rebuild batch similarities after sampling. Write (1-lambda)L_clip+lambda L_distill. If preprocessing costs C and repeated runs cost A online or R cached in the same units, savings require n(A-R)>C and A>R. Count feature bytes by variant, dimension and dtype.

**Resources.** [mobileclip](https://arxiv.org/pdf/2311.17049) p. 3 sec. 3.1 Eqs. 1-2 for replay and mixture, p. 6 Tables 2-3 for training and loss ablations.

**Figures.** Draw two shuffled batches reusing one cached image view but yielding different target rows.

**Boundaries.** Recall patient and affinity. Cache embeddings, since row probabilities depend on other candidates. Replaying an unrelated crop breaks correspondence.
