---
title: "Least squares"
part: 0
tier: standard
status: planned
map-parent: projections
question: "How do we fit a linear map when equations conflict?"
essence: "When linear equations have no exact solution, least squares takes the coefficients that minimise the sum of squared residuals. The fitted vector is then the projection of the target onto the column space of the matrix and is unique, while the coefficients are unique only if the columns are linearly independent."
graph-edges:
  needs: [projections, matmul]
  coveredBy: [linear]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Equations with no common solution
- projection: Projection onto the column space (main result)
- coefficients: Coefficients when the columns are dependent
- limits: What the squared criterion does not settle

## Left to other chapters

- projections: projection onto a single line
- linear: the normal equations, regression on data, solvers and history
- ridge: the squared penalty and nearly dependent columns
- pca: errors measured at a right angle to the fitted subspace
