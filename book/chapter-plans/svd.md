---
title: "Singular value decomposition"
part: 0
tier: standard
status: planned
map-parent: eigenvectors
question: "How can we describe the main directions of a rectangular matrix?"
essence: "SVD rotates into input directions, scales by singular values, then rotates into output directions."
graph-edges:
  needs: [matmul, eigenvectors]
  generalises:
    - { to: eigenvectors, why: "SVD extends eigendecomposition from square diagonalisable matrices to every rectangular matrix." }
research:
  pack: false
  sources: [mml]
---

## Old plan, to trim

Track input and output axes and stretch factors. Leave truncation to low-rank.
