---
title: "The DeiT distillation token"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Can a transformer learn two readouts?"
essence: "DeiT gives a vision transformer a second learned token with its own head, so the class token trains on the label and the distillation token on the teacher's top class while both share every block. In the published ImageNet comparison most of the gain comes from the hard teacher target itself, and the second token adds at most a few tenths of a point."
graph-edges:
  needs: [vit, soft-labels]
  coveredBy: [vit]
research:
  pack: false
  sources: [deit, vit]
---

## Topics

- disagree: Conflicting targets on one output
- tokens: The distillation token (main result)
- gradients: Gradient paths of the two losses
- eval: Readout at test time
- limits: Limits of a hard target

## Left to other chapters

- vit: patches, the class token and the encoder
- soft-labels: what a teacher's full distribution carries
- families: the other signals a student can copy
- patient: giving teacher and student the same crop
