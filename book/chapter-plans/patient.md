---
title: "Patient and consistent teachers"
part: 5
tier: short
status: reviewed
map-parent: families
question: "What happens if the teacher sees a different crop?"
essence: "Match both views during a long training run so that the target describes the student's input."
graph-edges:
  needs: [families, augmentation]
  coveredBy: [fitnets]
research:
  pack: false
  sources: [patient]
---

## Topics

- crop: Comparing functions at the same input
- consistent: The target under independent views
- mixup: Mixup as additional inputs
- patience: Training duration and evidence

## Old plan, to trim

**Core.** A crop may remove the object that made the teacher confident. Matching the teacher on the exact transformed input removes a source of target disagreement, and a longer run exposes more such inputs.

**Form.** Light. Compare fixed, independent and shared views with training length held fixed.

**Math.** For view a minimise expected CE between p_T(a(x)) and q_S(a(x)). With independent teacher view b, condition on the student's view and use linearity in the target to obtain the conditional mean teacher prediction. For mixup share both indices and coefficient. Vary duration separately.

**Resources.** [patient](https://arxiv.org/pdf/2106.05237) pp. 4-6 secs. 3.1.1-3.3 for consistency, mixup and schedules, p. 7 Table 1 for resolution controls.

**Figures.** Draw a two-object scene with disjoint crops and mark which target accompanies each.

**Boundaries.** Recall augmentation as sampling a transformation. Unlike DINO the goal is same-input imitation. Shared source image alone is insufficient.
