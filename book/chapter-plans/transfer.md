---
title: "Attention transfer"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Where does the teacher respond most strongly?"
essence: "Attention transfer matches the normalised map of how strongly each location of a hidden layer responds, summed over channels, between teacher and student layers that share a grid. It needs no learned adapter, but a perfect match says nothing about which features each location holds."
graph-edges:
  needs: [fitnets]
  coveredBy: [fitnets]
  tradesOff:
    - { to: fitnets, why: "Attention transfer needs no learned map and ignores the number and order of channels, but a perfect match says nothing about which features each location holds." }
research:
  pack: false
  sources: [transfer]
---

## Topics

- where: Spatial energy maps (main result)
- invariance: Invariances of the map
- fails: Information the map discards

## Left to other chapters

- fitnets: matching a hidden layer through a learned map
- families: which changes each kind of signal lets the student make
- soft-labels: matching output probabilities
