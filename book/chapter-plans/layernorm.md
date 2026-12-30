---
title: "Layer norm"
part: 2
tier: full
status: reviewed
tour: true
map-parent: residual
question: "How can each token control its own feature scale without batch statistics?"
essence: "Layer norm standardises features within each token and learns a scale and offset."
graph-edges:
  needs: [mlp, variance, backprop]
  coveredBy: [batchnorm]
  tradesOff:
    - { to: batchnorm, why: "Layer norm normalises within each token instead of across the batch, removing batch-size dependence at the cost of ignoring batch statistics." }
research:
  pack: false
  sources: [layernorm, transformer, groupnorm, zhu-nonorm, dong-rank, santurkar18]
---

## Topics

- introduction: Introduction and history
- axis: The axis of normalisation
- backward: The backward pass
- invariance: Invariances
- stream: Symmetry of the pre-LN transformer
- values: Effect on activation values
- evidence: Evidence and limits

## Old plan, to trim

Normalise one example's feature row. RMSNorm drops centring.
