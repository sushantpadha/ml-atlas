---
title: "Magnitude pruning"
part: 5
tier: standard
status: reviewed
map-parent: redundancy
question: "Can small weights go first?"
essence: "Rank weights by size and test the loss after zeroing the smallest."
graph-edges:
  needs: [redundancy]
  coveredBy: [redundancy]
research:
  pack: false
  sources: [han]
---

## Topics

- question: Choosing weights to remove
- taylor: The loss change from one deletion
- scale: Dependence on parameterisation
- retrain: Retraining with a fixed mask
- limits: Sparse storage and dense arithmetic

## Old plan, to trim

**Core.** Zeroing a small weight makes a small parameter change. That need not mean a small loss change, so test accuracy both immediately after pruning and after retraining the survivors.

**Form.** Light. Work a threshold and a rescaling counterexample.

**Math.** Choose a fixed retained count by absolute value with deterministic ties. For a twice differentiable loss expand the single-coordinate change as -g_i w_i + H_ii w_i^2/2 plus remainder. Near stationarity comparable curvatures motivate the ranking. Rescale adjacent bias-free ReLU layers by c and 1/c for c>0 to change ranks at fixed function.

**Resources.** [han](https://arxiv.org/pdf/1506.02626) p. 3 sec. 3 Fig. 2 for train, prune and retrain, pp. 4-5 Tables 1-2 for retained counts. Derive the local argument independently.

**Figures.** Draw before, masked and refitted scalar paths with the same output scale.

**Boundaries.** Use redundancy and recall a second derivative as local curvature. Irregular zeros alone leave dense shapes unchanged.
