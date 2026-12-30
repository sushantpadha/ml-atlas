---
title: "Vectors and dot products as similarity"
part: 0
tier: full
status: reviewed
tour: true
map-parent: shapes
question: "When does a large dot product mean that two vectors point the same way?"
essence: "The dot product of two nonzero vectors is the product of their lengths and the cosine of the angle between them, so as a similarity score it mixes direction with length. On vectors of unit length, ranking by dot product, by cosine and by Euclidean distance gives the same order."
graph-edges:
  needs: [shapes]
research:
  pack: false
  sources: [projection, clip]
---

## Topics

- long: A score that depends on length
- shadow: The dot product as a signed projection (main result)
- circle: Cosine similarity and Euclidean distance
- high: Scores of unrelated vectors in high dimension
- zero: When cosine and dot product mislead

## Left to other chapters

- matmul: all the dot products between two tables at once
- projections: the closest point to a vector on a line
- softmax: probabilities computed from scores
- clip: training two encoders through cosine scores
- scaling: dividing scores by the square root of the width
