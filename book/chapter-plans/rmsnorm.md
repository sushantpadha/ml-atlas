---
title: "RMSNorm"
part: 3
tier: short
status: reviewed
map-parent: block
question: "How can a layer control activation scale without subtracting the mean?"
essence: "RMSNorm divides features by their root mean square and applies a learned scale."
graph-edges:
  needs: [layernorm, variance]
  coveredBy: [block]
  sameIdea:
    - { to: dot, why: "Before learned gain, RMS normalization rescales a nonzero vector without changing its direction." }
  tradesOff:
    - { to: layernorm, why: "RMSNorm omits mean centering and uses one learned gain per feature.", source: rmsnorm }
research:
  pack: false
  sources: [rmsnorm, llama]
---

## Topics

- half: Root mean square normalisation
- why: Invariance and computational cost

## Old plan, to trim

Test scale and shift behaviour against LayerNorm. Keep residual ordering in block.
