---
title: "SimCLR"
part: 4
tier: standard
status: reviewed
map-parent: infonce
question: "Where do positive pairs come from without labels?"
essence: "SimCLR learns image features without labels by asking each augmented view of an image to pick out its other view among all the views in a batch. The augmentations decide what the features may ignore, and without colour distortion crops can be matched by their colours alone, which gives much weaker features."
graph-edges:
  needs: [infonce]
  coveredBy: [representation]
research:
  pack: false
  sources: [simclr]
---

## Topics

- shortcut: Colour statistics as a shortcut (main result)
- batch: In-batch candidates and the loss
- limits: Results, batch size and normalisation

## Left to other chapters

- infonce: the loss and its optimal score
- representation: linear probing and why the projection head is discarded
- moco: negatives beyond the current batch
- clip: two encoders, where the diagonal holds the targets
- batchnorm: batch statistics and how they couple examples
- dino: learning without negatives
