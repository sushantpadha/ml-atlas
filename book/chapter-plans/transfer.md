---
title: "Attention transfer"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Where does the teacher respond most strongly?"
essence: "Aggregate channels into spatial maps and match their normalised patterns."
graph-edges:
  needs: [fitnets]
  coveredBy: [fitnets]
research:
  pack: false
  sources: [transfer]
---

## Topics

- where: Spatial energy maps
- invariance: Invariances of the map
- fails: Information the map discards

## Old plan, to trim

**Core.** A student with different channels can still respond in the same places. Pooling channel energy and normalising the resulting map makes spatial emphasis comparable across networks.

**Form.** Light. Derive invariances and one failure case.

**Math.** For C by H by W activations sum squared values over channels at each site. Flatten, divide by the nonzero Euclidean norm and compare maps by Euclidean distance on a common grid. Prove invariance to channel permutation and global nonzero scaling. Specify how to handle zero maps.

**Resources.** [transfer](https://arxiv.org/pdf/1612.03928) pp. 3-5 sec. 3.1 Eqs. 1-2 for activation maps and normalised matching.

**Figures.** Draw two 2 by 2 channels and the pooled map before and after a swap.

**Boundaries.** Recall fitnets. Keep input-gradient transfer outside this example. These maps are distinct from transformer attention weights.
