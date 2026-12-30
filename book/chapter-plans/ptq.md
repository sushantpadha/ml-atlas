---
title: "Post-training quantisation"
part: 5
tier: standard
status: reviewed
map-parent: formats
question: "How do we choose a scale after training?"
essence: "Use calibration values to trade rounding error against clipping."
graph-edges:
  needs: [formats]
research:
  pack: false
  sources: [ptq, quant]
---

## Topics

- outlier: Outliers and the grid
- grid: Scale and zero point
- sweep: Choosing the clipping threshold
- heldout: Output error and validation
- transformer: Weight error and projection output error
- channels: Per-channel scales

## Appendix

- requantisation: Integer requantisation

## Old plan, to trim

**Core.** A single outlier can consume most of an integer grid. Calibration lets a frozen model trade clipping a tail against rounding the bulk more accurately.

**Form.** Heavy. Sweep clipping thresholds and inspect a held-out layer output.

**Math.** For b bits, s>0 and representable integer zero point z, clamp round(x/s)+z to [0,2^b-1] and reconstruct s(q-z). Bound in-range absolute error by s/2. For a symmetric signed grid with endpoints +/-Q set s=A/Q, then split empirical MSE by |x|<=A versus tails. Choose A on calibration data and compare per-tensor and per-channel choices.

**Resources.** [ptq](https://arxiv.org/pdf/2106.08295) p. 4 sec. 2.2 Eqs. 4-7 for the grid and pp. 9-10 sec. 3.1 Tables 1-2 for range selection. Quant p. 3 Eqs. 3-5 for rescaling products.

**Figures.** Plot the two error contributions on 100 values spaced across [-1,1] plus one 8 for Q=7.

**Boundaries.** Recall formats. Keep training for qat. The minimum tensor MSE need not maximise validation accuracy.
