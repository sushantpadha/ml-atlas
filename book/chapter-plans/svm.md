---
title: "SVMs and margins"
part: 1
tier: standard
status: reviewed
map-parent: linear
question: "Why prefer one separating hyperplane over another?"
essence: "On separable data a support vector machine takes the hyperplane whose smallest distance to a training point is largest, which is half the distance between the convex hulls of the two classes, and only points at that distance can fix it. The soft margin lets points violate the margin at a cost, a hinge loss beside a penalty on the squared weights."
graph-edges:
  needs: [linear]
  sameIdea:
    - { to: ridge, why: "Maximising the margin means minimising the squared norm of the weights, the quantity that ridge penalises." }
research:
  pack: false
  sources: [svm, boser92, rhul, bishop, soudry]
---

## Topics

- channel: The margin as a robustness radius
- margin: The maximum-margin hyperplane (main result)
- support: Support vectors and a certificate of optimality
- soft: The soft margin and the hinge loss
- origins: Dot products and kernels
- today: Evidence on handwritten digits
- limits: Limits of a margin comparison

## Left to other chapters

- ridge: the squared penalty in regression
- logistic: the log loss and predicted probabilities
- kernels: which similarity functions can replace the dot product
- triplet: a margin on differences of distances
