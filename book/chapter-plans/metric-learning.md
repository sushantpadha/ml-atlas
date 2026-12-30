---
title: "Metric learning"
part: 1
tier: standard
status: reviewed
map-parent: nearest-neighbours
question: "How can a model learn which examples should count as close?"
essence: "Metric learning fits a map of the inputs so that distance after the map is smaller for pairs that should be alike than for pairs that should not, usually by asking for a margin between the two. The distance reflects only the distinctions present in the chosen pairs, and training can fail by mapping every input to one point or on pairs that carry no information."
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
- stretch: A linear map and the margin (main result)
- deep: Learned networks as embeddings
- today: From one negative to a whole batch
- evaluate: Testing a learned space

## Left to other chapters

- nearest-neighbours: the rule that uses the distance
- triplet: the margin loss on triplets and the choice of negatives
- infonce: a softmax over many negatives
- clip: matching pairs from two modalities
- representation: why an encoder collapses and what prevents it
