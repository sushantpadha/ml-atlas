---
title: "Kernel regression, Nadaraya-Watson"
part: 1
tier: full
status: reviewed
tour: true
map-parent: kernels
question: "How can nearby training targets predict a new target?"
essence: "Take a nonnegative kernel-weighted average of training targets, normalized by the total weight."
graph-edges:
  needs: [kernels, expectation]
  coveredBy: [attention]
research:
  pack: false
  sources: [bishop, pooling, esl, coverhart, beyer99]
---

## Topics

- ask: Estimating a value from nearby measurements
- history: Local averages before attention
- why: The locally weighted mean
- width: The choice of bandwidth
- edges: Error at the edges and local linear regression
- attention: Relation to attention
- space: High dimensions and computational cost

## Appendix

- appendix-rate: bias and variance for small widths

## Old plan, to trim

Average local observations around a query. Attention learns the lookup.
