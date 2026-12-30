---
title: "Factoring a deployed layer"
part: 5
tier: short
status: reviewed
map-parent: redundancy
question: "When does factoring a weight save work?"
essence: "A dense layer with m outputs and n inputs can be replaced by two narrow maps of inner width r, which saves weights and multiply-accumulates exactly when r is below mn/(m+n). Its outputs before the bias then lie in at most r directions, so judge the replacement on the inputs the layer sees and measure its time."
graph-edges:
  needs: [low-rank]
  coveredBy: [structured]
research:
  pack: true
  sources: [denton14, svd-llm, asvd, lora, murphy, mml]
---

## Topics

- replacement: Replacing a trained layer
- count: The break-even rank (main result)
- inputs: Which inputs lose their output
- alternatives: Choosing the factors
- evidence: Measurements
- timing: Fewer operations and less time

## Appendix

- weighted: The best map of rank r for given inputs

## Left to other chapters

- low-rank: why truncating the SVD gives the closest matrix of a given rank
- lora: adding a low-rank update beside a base matrix that stays
- structured: removing whole units instead of narrowing one map
- ptq: storing lower precision, and grading a change on held-out layer inputs
