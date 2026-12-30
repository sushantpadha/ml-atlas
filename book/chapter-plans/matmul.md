---
title: "Matrices as maps and matmul as many dot products"
part: 0
tier: full
status: published
tour: true
map-parent: dot
question: "What does one entry of a matrix product compute?"
essence: "Each entry of a matrix product is the dot product of a row of the left matrix and a column of the right one. This definition is the one under which the product of two matrices applies one linear map and then the other."
graph-edges:
  needs: [dot, shapes]
research:
  pack: false
  sources: [matrix, torchmm]
---

## Topics

- two: Maps and comparisons
- cell: One entry as a dot product
- map: The product as a linear map (main result)
- pairs: The product as a table of comparisons
- cost: Arithmetic cost and the order of multiplication

## Left to other chapters

- shapes: the broadcasting rule for the leading axes
- mlp: why a nonlinearity stands between two linear layers
- attention: comparing every token with every other token
- lora: training a pair of thin factors
- linear-attention: regrouping a product to avoid the table of all pairs
- backprop: the order in which Jacobians are multiplied
- naive-matmul: running time and memory access of the product
