---
title: "Web pairs and false negatives"
part: 4
tier: full
status: published
tour: true
map-parent: clip
question: "What if another caption also fits?"
essence: "A batch of web pairs marks only the recorded caption of an image as correct, so the softmax loss lowers the score of any other caption that fits, most strongly when the model already gives it a high probability. When the valid captions are known, spreading the target evenly over them and placing it on their total probability ask for different scores."
graph-edges:
  needs: [clip, metrics]
  coveredBy: [infonce, clip]
research:
  pack: false
  sources: [clip, debiased]
---

## Topics

- problem: Errors in web labels
- push: Gradients on unmarked positives (main result)
- supcon: Supervised contrastive targets
- audit: Repeated images and their captions
- rate: False negatives in a class model

## Appendix

- debiasing: Debiasing the negative sampler

## Left to other chapters

- infonce: the loss, the choice of negative sampler and the chance that a negative collides
- clip: the loss over both retrieval directions
- temperature: how hard negatives take most of the gradient
- metrics: relevance and recall at K
- data: loading every valid caption of an image
- pretraining-data: filtering and duplicates in web corpora
