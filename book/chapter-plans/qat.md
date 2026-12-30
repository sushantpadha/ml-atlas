---
title: "Quantisation-aware training"
part: 5
tier: standard
status: reviewed
map-parent: ptq
question: "Can weights adapt to rounding?"
essence: "Simulate rounding in the forward pass and approximate its derivative during training."
graph-edges:
  needs: [ptq]
  coveredBy: [ptq]
  tradesOff:
    - { to: ptq, why: "Simulating rounding during training recovers accuracy lost under post-training quantisation at the cost of extra training compute." }
research:
  pack: false
  sources: [quant, ptq]
---

## Topics

- flat: The derivative of rounding
- surrogate: The straight-through estimator
- trace: A worked trajectory
- export: Matching the deployed kernel

## Old plan, to trim

**Core.** Rounding changes a network's forward predictions but has zero derivative almost everywhere. A surrogate backward pass lets floating weights adapt to the grid they will use at inference.

**Form.** Heavy. Trace a weight across a rounding boundary and specify an export check.

**Math.** Use PTQ's quantise-dequantise map for weights and activations in the forward pass. Substitute derivative one inside the fixed representable interval and zero outside, declaring the endpoint convention. Update latent real weights. Show how several sub-step updates can cross one bin and compare exported operator outputs with fake quantisation.

**Resources.** Quant pp. 5-6 sec. 3 Eqs. 12-14 for simulation and batch norm folding. PTQ pp. 19-20 sec. 4.1 Eqs. 36-37 for the straight-through estimator.

**Figures.** Draw the staircase, surrogate derivative and latent iterates on aligned axes.

**Boundaries.** Recall backprop. The surrogate is biased. Fake quantisation alone gives no integer-kernel speed measurement.
