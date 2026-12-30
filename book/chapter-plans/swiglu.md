---
title: "SwiGLU"
part: 3
tier: short
status: reviewed
map-parent: transformer-mlp
question: "How can a gated MLP change which features pass through?"
essence: "SwiGLU multiplies one linear branch by a SiLU-gated branch before projecting back to model width."
graph-edges:
  needs: [transformer-mlp, activations]
  coveredBy: [block]
  sameIdea:
    - { to: lstm, why: "A learned gate multiplies the content it controls." }
research:
  pack: false
  sources: [glu, llama, mistral]
---

## Topics

- gate: The SwiGLU feed-forward layer
- budget: Parameter budget and evidence

## Old plan, to trim

Trace multiplicative gates at a matched parameter budget. Compare transformer-mlp.
