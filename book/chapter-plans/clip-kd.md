---
title: "Comparing CLIP distillation methods"
part: 5
tier: full
status: reviewed
tour: true
map-parent: affinity
question: "How can we tell which loss helped?"
essence: "Hold the data, initialisation, student and budget fixed when comparing teacher signals."
graph-edges:
  needs: [affinity, fitnets, metrics]
  coveredBy: [affinity]
research:
  pack: false
  sources: [clipkd, tiny]
---

## Topics

- problem: Two rankings of the losses
- losses: Distribution and feature losses
- table: The CLIP-KD comparison
- design: A factorial design

## Old plan, to trim

**Core.** Feature matching wins a comparison in CLIP-KD while TinyCLIP emphasises affinity. The studies change the starting weights, data and objective together, so the reported rankings apply to their own training recipes.

**Form.** Heavy. Reconstruct a results table and design a crossed loss-by-initialisation experiment.

**Math.** Expand teacher-to-student KL as soft CE minus fixed teacher entropy. Contrast bidirectional distribution matching with squared error on aligned unit features, equal to twice one minus cosine per vector. CLIP-KD retains hard CLIP. For ViT-T/16 ImageNet zero-shot compare baseline 30.6%, CRD 31.9%, FD 34.2% and FD+ICL+CRD 34.9%. Compute within-table gains only.

**Resources.** Clipkd pp. 3-5 Eqs. 4-11, 14-16 and 18 for objectives, p. 5 Table 1 for numbers, p. 8 Table 5 and p. 13 Tables 6-7 for model and weight controls. Tiny p. 7 Table 2 for its distinct single-modality comparator.

**Figures.** Plot the four scores on one axis and draw a blank two-by-two study with random or inherited initialisation.

**Boundaries.** Recall fitnets and affinity. Hold data, student size, teacher, candidate pool, hard weight, tuning budget and seeds fixed. Inheritance, data and capacity are hypotheses. CRD here differs from the binary critic.
