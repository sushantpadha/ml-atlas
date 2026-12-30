---
title: "SVMs and margins"
part: 1
tier: standard
status: reviewed
map-parent: linear
question: "Why prefer one separating hyperplane over another?"
essence: "An SVM seeks a wide margin while penalizing margin violations."
graph-edges:
  needs: [linear]
  sameIdea:
    - { to: ridge, why: "A wide margin is a small squared weight." }
research:
  pack: false
  sources: [svm, boser92, rhul, bishop, soudry]
---

## Topics

- channel: The margin as a robustness radius
- margin: The maximum-margin hyperplane
- support: Support vectors and a certificate of optimality
- soft: The soft margin and the hinge loss
- origins: Dot products and kernels
- today: Evidence on handwritten digits
- limits: Limits of a margin comparison

## Old plan, to trim

Locate the points limiting a margin. Triplet uses relative distances instead.
