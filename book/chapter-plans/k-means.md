---
title: "K-means"
part: 1
tier: standard
status: reviewed
map-parent: nearest-neighbours
question: "How can we divide points into groups around representative centers?"
essence: "Alternate assigning each point to its closest center and replacing each center with its assigned points' mean."
graph-edges:
  needs: [nearest-neighbours, expectation]
research:
  pack: false
  sources: [bishop, kmeanspp, vqvae, pq, jukebox]
---

## Topics

- buoys: Assignments and centres
- down: Monotonicity, termination and initialisation
- count: Choosing K and the shape of a cluster
- codebook: Vector quantisation and codebooks

## Old plan, to trim

Alternate assignments and centres. EM softens assignments under a probability model.
