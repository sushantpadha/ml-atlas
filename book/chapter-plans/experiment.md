---
title: "Plan a small experiment"
part: 8
tier: full
status: done
tour: true
map-parent: paper
question: "Which comparison fits in laptop memory?"
essence: "To test on a 6 GB laptop whether a teacher's probabilities make better training targets than the recorded pairs, two copies of one small student are trained alike except for the target. Both runs must compare each image with the same number of captions, and the largest number that fits has to be measured, since parameter counts cannot predict it."
graph-edges:
  needs: [repository, a0, data, precision, checkpointing, accumulation, roofline, adamw, decay, effective-batch]
research:
  pack: false
  sources: [tiny, tiny-supp, repo, mixed]
---

## Topics

- question: One question, one laptop
- arms: Two arms that differ in one place (main result)
- ledger: Count the bytes before choosing B
- measure: Measure one warmed update
- accumulate: Accumulation keeps the pool small

## Left to other chapters

- paper: the paper's controlled comparisons
- repository: how the released script computes the loss
- data: stable image IDs and the Dataset
- precision: what each floating-point format stores per weight
- checkpointing: recomputing activations to save memory
- accumulation: adding microbatch gradients into one update
- effective-batch: which examples share a softmax
- results: what to report and when the student is worth it
