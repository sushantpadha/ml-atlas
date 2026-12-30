---
title: "Metric learning"
part: 1
tier: standard
status: reviewed
map-parent: nearest-neighbours
question: "How can a model learn which examples should count as close?"
essence: "Train an embedding so relevant pairs have smaller distances than irrelevant pairs."
graph-edges:
  needs: [nearest-neighbours, gradients]
  coveredBy: [representation]
research:
  pack: false
  sources: [lmnn, facenet, xing02, chopra05, hermans17, musgrave20]
---

## Topics

- wrong: Irrelevant coordinates in a distance
- history: From side information to embeddings
- stretch: A linear map and the margin
- deep: Learned networks as embeddings
- today: From one negative to a whole batch
- evaluate: Testing a learned space

## Old plan, to trim

Diagnose irrelevant similarity cues. Triplet specifies one ordering objective.
