---
title: "Shapes, batching and broadcasting"
part: 0
tier: full
status: published
tour: true
map-parent: null
question: "How can an output have the right shape but use the wrong examples?"
essence: "Broadcasting matches the axes of two arrays by position, counting from the last, and lets an axis of size one be read at any size. It cannot see what an axis means, so when axes of different meanings have equal sizes, a wrong alignment runs and returns an output of the correct shape."
graph-edges:
  needs: []
research:
  pack: false
  sources: [broadcast]
---

## Topics

- coincidence: Alignment by position
- index: Indices and their meaning
- right: The broadcasting rule and the error of a wrong alignment (main result)
- test: Tests that expose a wrong alignment
- loss: A broadcast inside a loss
- names: Alternatives that name the axes
- budget: Storage of the inputs and of the output

## Left to other chapters

- matmul: products that sum over a shared axis
- backprop: gradients through a whole network
- masks: which entries an attention mask hides
