---
title: "Number formats"
part: 5
tier: standard
status: reviewed
map-parent: redundancy
question: "Which numbers fit in a fixed bit budget?"
essence: "Exponent bits buy range and fraction bits buy local precision."
graph-edges:
  needs: [precision]
  coveredBy: [ptq]
research:
  pack: false
  sources: [mixed, quant]
---

## Topics

- budget: Range and precision
- grid: Spacing of floating point values
- round: Rounding an update
- integer: Uniform integer grids

## Old plan, to trim

**Core.** A bit budget must cover both the largest magnitude and the smallest useful increment. Floating point varies the spacing with magnitude, so a representable update can disappear when added to a larger weight.

**Form.** Light. Derive the grid and round one update.

**Math.** For normal binary numbers write sign times 2^e times (1+k/2^f), integer 0<=k<2^f. Spacing in [2^e,2^(e+1)) is 2^(e-f). For FP16 f=10 and normal e=-14 through 15, derive maximum 65504 and minimum positive subnormal 2^-24 with gradual underflow. Round 1+2^-12 to nearest and compare with accumulating in FP32.

**Resources.** Mixed pp. 2-3 secs. 3.1-3.2 for lost updates and exponent range. [quant](https://arxiv.org/pdf/1712.05877) p. 3 Eq. 1 for the constant-step integer contrast.

**Figures.** Draw adjacent grids immediately below and above 1 with the proposed update.

**Boundaries.** Precision covers compute and storage choices. PTQ chooses a grid. Subnormal spacing stays constant and hardware may flush those values.
