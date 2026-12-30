---
title: "Triplet loss"
part: 4
tier: standard
status: reviewed
map-parent: representation
question: "How far away should a wrong match be?"
essence: "The triplet loss asks that an anchor be closer to an example of its own identity than to one of another identity by a set margin, and charges any shortfall. A triplet that meets the margin gives no gradient, so training depends on how triplets are chosen."
graph-edges:
  needs: [representation]
  coveredBy: [representation]
  sameIdea:
    - { to: svm, why: "Both use a hinge loss, which is zero once the margin is met. The SVM applies it to one signed score, and the triplet loss to a difference of two distances." }
    - { to: metric-learning, why: "Both train on the same hinge over an anchor, a match and a non-match. Metric learning reaches it from distances under a linear map, and FaceNet applies it to deep face embeddings." }
research:
  pack: false
  sources: [facenet]
---

## Topics

- margin: Ordering with a margin
- two: Active and satisfied triplets
- mining: Selecting triplets and measured accuracy (main result)

## Left to other chapters

- svm: the hinge loss and the maximum margin
- metric-learning: distances under a linear map, the hardest examples within a batch, and how to evaluate an embedding
- infonce: the softmax loss over many candidates
- representation: what pairs of views teach without labels
