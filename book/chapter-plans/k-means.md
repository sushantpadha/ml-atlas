---
title: "K-means"
part: 1
tier: standard
status: reviewed
map-parent: nearest-neighbours
question: "How can we divide points into groups around representative centers?"
essence: "K-means alternates between assigning each point to its nearest centre and moving each centre to the mean of its points, which never raises the total squared distance and so stops after finitely many rounds. The stopping point need not be the best one, and k-means++ chooses initial centres with a bound on the expected cost."
graph-edges:
  needs: [nearest-neighbours, expectation]
research:
  pack: false
  sources: [bishop, kmeanspp, vqvae, pq, jukebox]
---

## Topics

- buoys: Assignments and centres
- down: Monotonicity, termination and initialisation (main result)
- count: Choosing K and the shape of a cluster
- codebook: Vector quantisation and codebooks

## Left to other chapters

- recipe: the mean as the minimiser of squared error
- nearest-neighbours: predicting from the closest stored examples
- em: soft assignments under a mixture model
