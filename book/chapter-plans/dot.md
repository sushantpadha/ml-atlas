---
title: "Vectors and dot products as similarity"
part: 0
tier: full
status: reviewed
tour: true
map-parent: shapes
question: "Why does a dot product measure alignment?"
essence: "It sums pairwise coordinate products, so unit vectors have a larger dot product when their directions align."
graph-edges:
  needs: [shapes]
research:
  pack: false
  sources: [projection, clip]
---

## Topics

- long: A score that depends on length
- shadow: The dot product as a signed projection
- circle: Cosine similarity and Euclidean distance
- high: Scores of unrelated vectors in high dimension
- zero: When cosine and dot product mislead

## Old plan, to trim

Separate length from alignment. Leave the closest-point argument to projections.
