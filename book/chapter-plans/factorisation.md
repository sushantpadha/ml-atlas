---
title: "Factoring a deployed layer"
part: 5
tier: short
status: reviewed
map-parent: redundancy
question: "When does factoring a weight save work?"
essence: "Replace a dense map by two smaller products and test which input directions the replacement preserves."
graph-edges:
  needs: [redundancy, low-rank]
  coveredBy: [redundancy]
research:
  pack: true
  sources: [denton14, svd-llm, asvd, lora, murphy, mml]
---

## Topics

- replacement: Replacing a trained layer
- count: The break-even rank
- inputs: Which inputs lose their output
- alternatives: Choosing the factors
- evidence: Measurements
- timing: Fewer operations and less time

## Appendix

- weighted: The best map of rank r for given inputs
