---
title: "Low-rank approximation"
part: 0
tier: standard
status: planned
map-parent: svd
question: "How can we store an approximate matrix with fewer numbers?"
essence: "Keeping the r largest singular values of a matrix and their singular vectors gives a matrix of rank at most r that is closest to the original in Frobenius norm. Stored as two thin factors, an m by n matrix of rank r takes (m + n) r numbers in place of m n."
graph-edges:
  needs: [svd]
research:
  pack: false
  sources: [mml]
---

## Topics

- introduction: Storing a matrix through fewer directions
- factors: Rank and storage in two factors
- truncation: The best approximation of a given rank (main result)
- choice: The singular value spectrum and the choice of rank
- limits: When small singular values matter

## Left to other chapters

- matmul: the arithmetic cost of a factored product
- svd: existence of the decomposition
- pca: low rank approximation of centred data
- factorisation: truncation weighted by the inputs of a layer
- lora: a low rank update trained on top of fixed weights
