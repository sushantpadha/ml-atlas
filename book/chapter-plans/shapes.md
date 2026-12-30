---
title: "Shapes, batching and broadcasting"
part: 0
tier: full
status: reviewed
tour: true
map-parent: null
question: "How can an output have the right shape but use the wrong examples?"
essence: "Broadcasting aligns axes from the right. A singleton tells the operation which input to reuse."
graph-edges:
  needs: []
research:
  pack: false
  sources: [broadcast]
---

## Topics

- coincidence: Alignment by position
- index: Indices and their meaning
- right: The broadcasting rule and the error of a wrong alignment
- test: Tests that expose a wrong alignment
- loss: A broadcast inside a loss
- names: Alternatives that name the axes
- budget: Storage of the inputs and of the output

## Old plan, to trim

Track singleton reuse across examples. Matmul supplies the contraction rule.
