---
title: "Singular value decomposition"
part: 0
tier: standard
status: planned
map-parent: eigenvectors
question: "How can we describe the main directions of a rectangular matrix?"
essence: "Every real matrix takes some orthonormal input directions to orthogonal output directions, stretching each by a non-negative singular value. It is therefore a change of orthonormal input axes, a scaling and a change of orthonormal output axes, and the number of nonzero singular values is its rank."
graph-edges:
  needs: [matmul, eigenvectors]
  generalises:
    - { to: eigenvectors, why: "The singular value decomposition exists for every matrix. For a symmetric positive semidefinite matrix it can be taken to be the orthonormal eigendecomposition." }
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Stretch factors of a rectangular matrix
- theorem: Existence of the singular value decomposition (main result)
- eigen: Relation to the eigenvectors of the symmetric products
- norms: Rank and matrix norms from singular values
- limits: Uniqueness of the singular vectors

## Left to other chapters

- eigenvectors: eigenvectors of square matrices
- low-rank: truncating the decomposition and its optimality
- pca: directions of variance in centred data
- ridge: shrinkage along singular directions
- lora: trained updates of low rank
