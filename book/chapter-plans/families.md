---
title: "Distillation families"
part: 5
tier: full
status: reviewed
tour: true
map-parent: soft-labels
question: "What can a student copy?"
essence: "Match predictions, internal features or relations among examples."
graph-edges:
  needs: [soft-labels]
  coveredBy: [soft-labels]
research:
  pack: false
  sources: [survey, fitnets, rkd]
---

## Topics

- what: Responses, features and relations
- rotate: Invariance under rotation
- choose: Choosing the invariances

## Old plan, to trim

**Core.** Two students can agree on predictions while representing inputs in different coordinates. Choose the object to match by asking which transformations the student should be free to make.

**Form.** Light. Apply three tests to one rotated representation.

**Math.** For B examples compare class KL, squared feature residual after a width adapter and squared Gram residual on HH^T. For orthogonal R prove HR preserves the Gram matrix, generally changes raw features and preserves logits with a compensating R^T on the head. State which tests require paired rows or aligned classes.

**Resources.** [survey](https://arxiv.org/pdf/2006.05525) pp. 4-7 Fig. 3 and secs. 2.1-2.3 for the taxonomy. FitNets p. 3 Eq. 3 and RKD p. 3 Eq. 5 for concrete targets.

**Figures.** Draw the same triangle before and after a quarter turn with one corresponding coordinate highlighted.

**Boundaries.** Recall soft-labels. Leave adapters to fitnets and geometry to relational. Teacher update schedules form a separate choice.
