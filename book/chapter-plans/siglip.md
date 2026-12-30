---
title: "SigLIP"
part: 4
tier: standard
status: published
map-parent: clip
question: "Must every caption compete for one unit of probability?"
essence: "SigLIP replaces the softmax over a batch by a separate logistic loss for each image-caption pair, with one shared learned bias that absorbs the rarity of matches. The score matrix can then be computed in blocks and discarded, though the number of dot products is unchanged."
graph-edges:
  needs: [clip, logistic]
  coveredBy: [clip]
  sameIdea:
    - { to: logistic, why: "SigLIP runs a logistic regression on every image and caption pair of a batch to say whether the two belong together. Its one input is their cosine, which comes from encoders that train at the same time." }
  fixes:
    - { to: clip, why: "CLIP's softmax needs a whole row of scores before there is any loss. A sigmoid loss on each pair lets the score matrix be computed in blocks and discarded, with the same number of dot products.", source: siglip }
research:
  pack: false
  sources: [siglip]
---

## Topics

- problem: Memory cost of the softmax normaliser
- loss: One logistic regression per pair (main result)
- bias: The bias and the prior odds
- chunks: Evaluation in blocks
- evidence: Accuracy against batch size

## Left to other chapters

- clip: the softmax loss and how its computation is sharded
- logistic: the log loss for a yes or no label
- infonce: the softmax over candidates and its density ratio
- noise: false negatives
