---
title: "Decoupled distillation"
part: 5
tier: standard
status: published
map-parent: families
question: "Why separate the true class from the others?"
essence: "The distillation divergence is a term for the true class against all others plus a term over the wrong classes, and the second is weighted by the teacher's probability that the label is wrong. Decoupled distillation replaces both coefficients with constants, a new loss whose weights must be tuned and in which a large weight also amplifies the teacher's mistakes."
graph-edges:
  needs: [soft-labels]
  coveredBy: [soft-labels]
  fixes:
    - { to: soft-labels, why: "Ordinary distillation weights the ranking of the wrong classes by the teacher's probability that the label is wrong, so a confident teacher passes on little of it. Decoupled distillation splits the divergence at the label and gives that ranking a constant weight of its own.", source: dkd }
research:
  pack: false
  sources: [dkd]
---

## Topics

- weight: The weight on wrong classes
- partition: Splitting the divergence at the label (main result)
- three: A three-class example
- decouple: Independent weights

## Appendix

- convexity: Convexity after reweighting the conditional loss

## Left to other chapters

- soft-labels: what a softened distribution carries and how a student fits it
- t-squared: the factor of the squared temperature on the loss
- families: copying features or relations in place of outputs
