---
title: "Eigenvectors"
part: 0
tier: standard
status: planned
map-parent: matmul
question: "Which directions keep their direction under a square linear map?"
essence: "An eigenvector of a square matrix is a nonzero vector that the matrix only scales, by a factor called its eigenvalue. A real symmetric matrix has an orthonormal basis of eigenvectors with real eigenvalues, and in that basis it scales each coordinate separately."
graph-edges:
  needs: [matmul]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Directions that a linear map preserves
- definition: Eigenvectors and eigenvalues
- symmetric: Orthonormal eigenvectors of a symmetric matrix (main result)
- quadratic: Quadratic forms and positive semidefinite matrices
- limits: Rotations and matrices without a basis of eigenvectors

## Left to other chapters

- matmul: a matrix as a linear map
- svd: rectangular matrices and non-square maps
- curvature: eigenvalues of the Hessian and stable step sizes
- pca: eigenvectors of a data matrix and directions of variance
