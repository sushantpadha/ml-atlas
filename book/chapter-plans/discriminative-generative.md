---
title: "Discriminative and generative models"
part: 1
tier: standard
status: reviewed
map-parent: recipe
question: "What does each type of classifier learn?"
essence: "A discriminative model learns a target given input. A generative model learns a joint distribution or class-conditioned inputs."
graph-edges:
  needs: [recipe, random-variables]
  coveredBy: [logistic]
research:
  pack: false
  sources: [bishop, ngjordan, cs229, efron75]
---

## Topics

- fog: Two routes to one posterior
- extra: What a model of the inputs adds
- race: Sample efficiency against asymptotic error
- modern: Language models and contrastive models

## Old plan, to trim

Contrast direct conditional prediction with joint modelling. GDA supplies a fitted example.
