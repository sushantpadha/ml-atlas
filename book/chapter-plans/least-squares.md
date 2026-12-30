---
title: "Least squares"
part: 0
tier: standard
status: planned
map-parent: projections
question: "How do we fit a linear map when equations conflict?"
essence: "Choose parameters that minimize the sum of squared residuals, or project the targets onto the design matrix's column space."
graph-edges:
  needs: [projections, matmul]
  coveredBy: [linear]
research:
  pack: false
  sources: [mml]
---

## Old plan, to trim

Project onto the column space and address nonunique coefficients. Linear interprets the residuals.
