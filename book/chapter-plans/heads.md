---
title: "Multi-head attention"
part: 3
tier: full
status: published
tour: true
map-parent: attention
question: "Why split attention into several heads?"
essence: "A single attention head weights every feature of its output with the same weights. Several heads that split the model width, each with its own weights and mixed by one output matrix, lift this restriction without adding projection weights."
graph-edges:
  needs: [attention, matmul, shapes]
  coveredBy: [block]
  sameIdea:
    - { to: low-rank, why: "Each head writes through a space of only d_h dimensions, so its contribution has rank at most d_h." }
research:
  pack: false
  sources: [transformer, prunedheads]
---

## Topics

- corner: Convex mixtures of fixed values (main result)
- split: Head dimensions and computational cost
- mix: Output projection and rank
- need: The use of heads in trained models

## Left to other chapters

- attention: the single head, and the experiment that varies the number of heads
- block: the layer at fixed weights as a sum of Kronecker products
- structured: removing heads to make a model smaller
- mqa: sharing one key and value head among the query heads
- a0: building the layer and testing the head reshape
