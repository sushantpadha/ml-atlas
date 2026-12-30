---
title: "SwiGLU"
part: 3
tier: short
status: published
map-parent: transformer-mlp
question: "How can a gated MLP change which features pass through?"
essence: "SwiGLU replaces the MLP's hidden layer by the product of two linear projections, one passed through the smooth function SiLU, so a hidden unit can multiply two features of a token. At equal parameter count its hidden width is two thirds as large."
graph-edges:
  needs: [transformer-mlp, activations]
  coveredBy: [block]
  sameIdea:
    - { to: lstm, why: "In both, a learned gate multiplies the content it controls." }
research:
  pack: false
  sources: [glu, llama, mistral]
---

## Topics

- gate: The SwiGLU feed-forward layer (main result)
- budget: Parameter budget and evidence

## Left to other chapters

- transformer-mlp: the plain two-layer MLP and its cost
- block: the table of variants and running attention and MLP in parallel
- activations: SiLU and other activation functions
