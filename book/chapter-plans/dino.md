---
title: "Self-distillation and DINO"
part: 4
tier: standard
status: reviewed
map-parent: moco
question: "Who teaches when labels are missing?"
essence: "A moving average of the student provides targets across different views."
graph-edges:
  needs: [moco, vit, cross-entropy]
  coveredBy: [representation]
  tradesOff:
    - { to: simclr, why: "Self-distillation with a centring teacher avoids explicit negative pairs entirely while learning strong visual features.", source: dino }
research:
  pack: false
  sources: [dino, byol, simsiam, barlow, vicreg]
---

## Topics

- moving: A teacher made from past weights
- views: Global and local views
- targets: Centring and sharpening
- updates: One training step
- collapse: Two forms of collapse
- limits: Results and sensitivity to the settings

## Old plan, to trim

**Core.** Without labels a teacher can come from earlier student weights. Asking local views to predict a global view encourages agreement across crops, but a constant predictor can also agree. Inspect how centring and sharpening change that failure mode.

**Form.** Heavy. Trace one multi-crop step and diagnose two collapsed outputs.

**Math.** For teacher logits v subtract running centre c before softmax at T_t. Compare detached global targets with student softmax at T_s on every different view. With two global and L local crops average 2(L+1) terms. Update teacher by EMA of student weights and centre by EMA of mean raw teacher logits. Compare uniform and single-class collapse via entropy.

**Resources.** [dino](https://arxiv.org/pdf/2104.14294) pp. 3-4 sec. 3 Eqs. 1-4 and Algorithm 1 for updates, p. 9 sec. 5.3 Eq. 5 for the entropy diagnostic.

**Figures.** Draw the allowed edges for two global and two local views, with teacher gradients stopped.

**Boundaries.** Recall MoCo's moving encoder. There is no negative queue here. The stabilisers give empirical protection, not a proof against collapse.
