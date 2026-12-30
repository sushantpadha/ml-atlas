---
title: "MobileCLIP"
part: 5
tier: standard
status: published
map-parent: affinity
question: "Can we move some teacher work out of the training loop?"
essence: "A teacher's embedding depends only on its own input, so for augmented views and captions fixed in advance it can be computed once and stored, while the probabilities must be formed again from each batch. Storing saves time only if later epochs repay the preparation, and a finite set of views limits reuse."
graph-edges:
  needs: [clip, affinity]
  coveredBy: [affinity]
  makesPractical:
    - { to: affinity, why: "Storing the teacher's embeddings once removes its encoders from the training loop. Each batch still has to form its own teacher distributions.", source: mobileclip }
research:
  pack: false
  sources: [mobileclip]
---

## Topics

- problem: The cost of an online teacher
- cache: Storing and replaying teacher embeddings (main result)
- breakeven: Break-even and storage

## Left to other chapters

- affinity: the distillation loss over both directions
- patient: why teacher and student must see the same view
- clip: the contrastive loss and the two encoders
