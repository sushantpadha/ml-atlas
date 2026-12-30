---
title: "A tour of TinyCLIP"
part: 8
tier: full
status: done
tour: true
map-parent: null
question: "What has to survive when two encoders shrink?"
essence: "A table of scores between the photographs and captions of a batch gives one set of probabilities along its rows and another down its columns. TinyCLIP trains two smaller encoders to copy both sets from a large teacher, which asks them to keep how close the other choices came and not only which one won."
graph-edges:
  needs: []
research:
  pack: false
  sources: [clip, tiny, softloss]
---

## Topics

- harbour: Which picture goes with the sentence?
- square: Read the same square twice
- coordinates: Build the square with a pencil
- student: What changes when the towers shrink? (main result)
- route: Where the tour takes you

## Left to other chapters

- clip: the two encoders and how they are trained
- affinity: the loss in both directions and its gradient
- inheritance: which weights a smaller tower starts with
- stages: how the sizes change between training runs
- paper: the controlled comparisons in the TinyCLIP paper
- repository: the launch script and its flags
- experiment: what to measure so that a run fits in 6 GB
