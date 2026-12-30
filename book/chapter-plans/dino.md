---
title: "Self-distillation and DINO"
part: 4
tier: standard
status: reviewed
map-parent: moco
question: "Who teaches when labels are missing?"
essence: "DINO trains a network, without labels or negatives, to match from one view of an image the output that a moving average of its own past weights gives for another view. Centring and sharpening that target work against the two kinds of constant output, though nothing proves that training will not collapse."
graph-edges:
  needs: [moco, cross-entropy]
  coveredBy: [representation]
  tradesOff:
    - { to: simclr, why: "DINO needs no negatives, so it needs no large batch to supply them. It gives up the guard they provide, since a constant output would solve its objective and avoiding that depends on the slow teacher and on tuned centring and sharpening.", source: dino }
research:
  pack: false
  sources: [dino, byol, simsiam, barlow, vicreg]
---

## Topics

- moving: A teacher made from past weights
- views: Global and local views
- targets: Centring and sharpening (main result)
- updates: One training step
- collapse: Two forms of collapse
- limits: Results and sensitivity to the settings

## Left to other chapters

- moco: the queue of negatives and the momentum encoder
- simclr: negatives drawn from the batch
- representation: agreement, collapse and linear probing
- soft-labels: cross-entropy toward a teacher's distribution
- masked-image: learning by predicting hidden patches
- patient: what happens when a teacher sees another crop
- vit: patches and the class token
