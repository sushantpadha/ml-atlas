---
title: "Representation learning"
part: 4
tier: full
status: reviewed
tour: true
map-parent: null
question: "Which features should two views share?"
essence: "A representation is a vector computed from an input, meant to keep the differences that later tasks need and ignore the rest. Augmented views of one image can say what to ignore without labels, but a constant output also makes views agree, so training needs a further mechanism that keeps different images apart."
graph-edges:
  needs: [dot, variance]
research:
  pack: false
  sources: [simclr]
---

## Topics

- nuisance: Invariance from pairs of views
- agreement: Agreement and collapse (main result)
- probe: Linear probing

## Left to other chapters

- triplet: the margin loss and the choice of negatives
- infonce: the softmax loss over candidates and its optimal score
- simclr: crops, colour distortion and the shortcut they close
- moco: negatives kept from earlier batches
- dino: agreement without negatives, under a moving-average teacher
- masked-image: learning by predicting hidden patches
- augmentation: label-preserving transformations as extra training examples
- metric-learning: learned distances from labelled pairs
