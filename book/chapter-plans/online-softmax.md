---
title: "Online softmax"
part: 6
tier: full
status: reviewed
map-parent: softmax-tiling-problem
question: "How can one row's softmax be updated after a new tile arrives?"
essence: "Online softmax reads a row of scores in pieces, keeps the largest score so far and the sum of exponentials relative to it, and rescales that sum by one factor when the maximum rises. The same factor updates a weighted sum of values, so in exact arithmetic one pass gives an attention output from a state that does not grow with the row."
graph-edges:
  needs: [softmax-tiling-problem]
  coveredBy: [flashattention]
  sameIdea:
    - { to: masks, why: "A hidden key adds zero mass to the running denominator." }
    - { to: state-space-models, why: "Partial results merge in any grouping because the update is associative." }
  makesPractical:
    - { to: flashattention, why: "Keeping a running maximum and sum for each row lets FlashAttention fold in one block of keys at a time, so it never stores the score matrix.", source: flash }
research:
  pack: false
  sources: [online, flash]
---

## Topics

- late: Softmax in one, two and three passes
- mass: Changing the reference of a sum
- merge: The recurrence and its associativity (main result)
- values: The weighted sum of values
- test: Evidence, related algorithms and limits

## Left to other chapters

- softmax-tiling-problem: why tiles cannot be normalised alone
- flashattention: the tiled algorithm that uses the recurrence
- flashattention-2: which of the two partial sums to store
- flashattention-backward: using the row statistics in the backward pass
- masks: which keys are hidden
- softmax: the function and its shift invariance
