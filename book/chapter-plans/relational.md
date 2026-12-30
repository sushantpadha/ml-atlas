---
title: "Relational distillation"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Can we agree without sharing coordinates?"
essence: "Relational distillation asks the student to reproduce the teacher's ratios of distances and cosines of angles among the examples of a batch, so feature widths may differ. A student that equals the teacher up to shift, rotation, reflection and uniform scale has zero loss, so the loss alone does not fix a classifier's outputs."
graph-edges:
  needs: [families]
  coveredBy: [fitnets]
  tradesOff:
    - { to: fitnets, why: "Comparing distances and angles inside each network needs no map between widths, but it leaves the student's coordinates free, so this loss alone does not fix the student's outputs." }
research:
  pack: false
  sources: [rkd]
---

## Topics

- widths: Comparisons within one network
- distances: Normalised distances (main result)
- angles: Angles between triples
- invariance: Similarity transformations
- cost: Cost and degenerate batches

## Left to other chapters

- families: which changes each kind of signal lets the student make
- fitnets: matching coordinates through a learned map
- soft-labels: matching output probabilities
