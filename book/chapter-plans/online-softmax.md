---
title: "Online softmax"
part: 6
tier: full
status: reviewed
map-parent: softmax-tiling-problem
question: "How can one row's softmax be updated after a new tile arrives?"
essence: "Maintain a running maximum and rescaled exponential sum, then update the weighted value sum with the same rescaling."
graph-edges:
  needs: [softmax-tiling-problem]
  coveredBy: [flashattention]
  sameIdea:
    - { to: masks, why: "A hidden key adds zero mass to the running denominator." }
    - { to: state-space-models, why: "Partial results merge in any grouping because the update is associative." }
  makesPractical:
    - { to: flashattention, why: "Single-pass running max and normaliser updates let FlashAttention stream attention blocks without reading logits twice.", source: triton-softmax }
research:
  pack: false
  sources: [online, flash]
---

## Topics

- late: Softmax in one, two and three passes
- mass: Changing the reference of a sum
- merge: The recurrence and its associativity
- values: The weighted sum of values
- test: Evidence, related algorithms and limits

## Old plan, to trim

Rescale accumulated mass when the maximum changes. Flashattention carries weighted values too.
