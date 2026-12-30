---
title: "Projections"
part: 0
tier: standard
status: planned
map-parent: dot
question: "What is the closest point to a vector on a line?"
essence: "The point of a line closest to a vector is the one whose error is at a right angle to the line. For the line through the origin along a nonzero vector u, the point closest to x is u scaled by the dot product of u and x divided by the squared length of u."
graph-edges:
  needs: [dot]
  coveredBy: [linear]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: The closest point on a line
- line: Orthogonality and the projection formula (main result)
- limits: Zero directions and other measures of distance

## Left to other chapters

- dot: the dot product as a signed length
- least-squares: projection onto the span of several columns
- linear: the fitted values of a regression
- pca: the subspace closest to a set of points
