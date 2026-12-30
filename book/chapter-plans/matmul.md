---
title: "Matrices as maps and matmul as many dot products"
part: 0
tier: full
status: reviewed
tour: true
map-parent: dot
question: "What does one entry of a matrix product compute?"
essence: "Entry i,j is the dot product of row i of the left matrix and column j of the right matrix."
graph-edges:
  needs: [dot, shapes]
research:
  pack: false
  sources: [matrix, torchmm]
---

## Topics

- two: Maps and comparisons
- cell: One entry as a dot product
- map: The product as a linear map
- pairs: The product as a table of comparisons
- cost: Arithmetic cost and the order of multiplication

## Old plan, to trim

Trace input and output axes through a bank of dot products. CLIP chooses the retrieval orientation.
