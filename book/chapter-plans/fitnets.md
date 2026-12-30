---
title: "FitNets and feature matching"
part: 5
tier: full
status: published
tour: true
map-parent: families
question: "How can layers of different widths agree?"
essence: "FitNets trains the lower layers of a student to predict a middle layer of the teacher through a learned map, so the two layers may differ in width and need not share coordinates. This first pass needs matching spatial sites, and only sets the starting weights for a second pass on labels and teacher outputs."
graph-edges:
  needs: [soft-labels, mlp]
research:
  pack: false
  sources: [fitnets]
---

## Topics

- hint: A target for a middle layer (main result)
- gradient: Gradient of the hint loss
- stages: Two-stage training
- align: Spatial alignment and evidence

## Left to other chapters

- soft-labels: the softened output loss used in the second pass
- families: which changes each kind of signal lets the student make
- transfer: matching pooled maps of where the channels respond
- relational: matching distances and angles between examples
- crd: a contrastive loss on paired features
- clip-kd: comparing feature matching with other signals under one protocol
- chain: the chain rule
