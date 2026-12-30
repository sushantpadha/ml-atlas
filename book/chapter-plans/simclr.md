---
title: "SimCLR"
part: 4
tier: standard
status: reviewed
map-parent: infonce
question: "Where do positive pairs come from without labels?"
essence: "Two random crops of one image supply a pair, while views of other images compete with it."
graph-edges:
  needs: [infonce]
  coveredBy: [representation]
research:
  pack: false
  sources: [simclr]
---

## Topics

- shortcut: Colour statistics as a shortcut
- batch: In-batch candidates and the loss
- limits: Results, batch size and normalisation

## Old plan, to trim

**Core.** A model can match two crops by their colour statistics. Randomising colour independently makes that shortcut less reliable, and the choice of transforms becomes part of the supervision.

**Form.** Heavy. Walk through a three-image batch and read the augmentation ablation.

**Math.** For B distinct images sample two views each. Unit-normalise projected features, mask the self score and apply infonce to each ordered anchor with its sibling as target. Average 2B terms with 2B-1 candidates each. At B=1 the loss vanishes.

**Resources.** SimCLR pp. 2-3 Eq. 1 and Algorithm 1 for pairing, p. 4 sec. 3.1 Fig. 5 for joint transformations, p. 6 Fig. 8 for probe placement.

**Figures.** Draw a 6 by 6 mask with separate self and sibling marks.

**Boundaries.** Recall random augmentation and representation. MoCo changes the candidate pool. Removing the diagonal here would remove the positive in CLIP.
