---
title: "Soft labels"
part: 5
tier: full
status: published
tour: true
map-parent: redundancy
question: "When two teachers give the same answer with the same confidence, what more can their probabilities teach a student?"
essence: "A teacher's probabilities record how it ranks the classes other than its top choice, which a predicted label does not. A student matches them at a shared temperature exactly when the gap between every pair of its logits, the scores before softmax, equals the teacher's gap."
graph-edges:
  needs: [softmax, entropy]
  sameIdea:
    - { to: dino, why: "Both train a student by cross-entropy toward a teacher's softmax output. In distillation the teacher is already trained and its outputs are classes, while DINO's teacher is a moving average of the student and its outputs have no assigned meaning." }
research:
  pack: true
  sources: [kd, bucila-compression, ba-caruana-logits, dkd, muller-label-smoothing, menon-probability-targets, cho-hariharan, stanton-fidelity, phuong-lampert, tiny]
---

## Topics

- winner: Log odds at a shared temperature
- match: Cross-entropy minimisation in the student logits (main result)
- temperature: The high-temperature limit of cross-entropy
- mix: Joint fitting with observed labels
- conditional: Conditional probabilities over incorrect classes
- alternatives: Targets for model compression
- evidence: Teacher accuracy, probability estimates and student fidelity
- limits: Limits and open questions

## Appendix

- linear: The span of the transfer inputs
- decoupled-curvature: Reweighting and convexity
- high-temperature-bound: Error at finite temperature

## Left to other chapters

- t-squared: why the softened loss is multiplied by the squared temperature
- decoupled: weighting the label and the wrong classes separately
- families: copying features or relations in place of outputs
- affinity: matching distributions over the images and texts of a batch
- cross-entropy: the cross-entropy loss
- kl: the KL divergence and its two directions
