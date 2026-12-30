---
title: "FitNets and feature matching"
part: 5
tier: full
status: reviewed
tour: true
map-parent: families
question: "How can layers of different widths agree?"
essence: "Learn a projection into the teacher's feature space and penalise the residual."
graph-edges:
  needs: [families, mlp]
research:
  pack: false
  sources: [fitnets]
---

## Topics

- hint: A target for a middle layer
- gradient: Gradient of the hint loss
- stages: Two-stage training
- align: Spatial alignment and evidence

## Old plan, to trim

**Essence.** A student can predict an intermediate teacher activation through a learned regressor even when their channel counts differ. Fitting this regressor and the student prefix gives the full network an initialisation for output distillation.

**Main result.** Stack corresponding spatial sites as rows of student features $S$ and fixed teacher hints $H$. For widths $s,t$ choose an $s$ by $t$ adapter $A$. Differentiating $\|SA-H\|_F^2/2$ gives $(SA-H)A^\top$ at the guided layer. Train the prefix and adapter, discard the adapter, then optimise the whole student on labels and teacher outputs. At unequal resolutions specify which receptive fields correspond before comparing tensors.

**Sections.** Hint training for deep students. Spatial alignment and regression. Stage-wise optimisation. Activation maps and relational geometry. Contrastive representation distillation. Matched augmentations and training duration.

**Boundary.** Use FitNets, pp. 3-4, Equation 3 and Algorithm 1. Compare `transfer`, pp. 3-5, `rkd`, pp. 3-4, `crd`, pp. 3-4, and `patient`, pp. 4-7. The binary critic in `crd` differs from CLIP-KD's distribution loss. `affinity` matches cross-modal probabilities without an adapter.
