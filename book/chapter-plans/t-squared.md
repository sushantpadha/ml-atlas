---
title: "The squared temperature factor"
part: 5
tier: full
status: reviewed
tour: true
map-parent: soft-labels
question: "Why do gradients shrink at high temperature?"
essence: "For fixed logits, softening shrinks both the probability gap and the derivative of scaled logits."
graph-edges:
  needs: [soft-labels, chain, kl]
  coveredBy: [soft-labels]
research:
  pack: false
  sources: [kd]
---

## Topics

- shrink: Gradient of the softened loss
- limit: The high-temperature limit
- numbers: Numerical check and low temperature

## Old plan, to trim

**Core.** Softening both distributions reduces their difference and also shrinks the derivative through the logits. A factor T squared keeps the leading soft gradient comparable to the hard gradient as T rises.

**Form.** Light. Derive the limit and test the rate numerically.

**Math.** Expand the log normaliser in CE and differentiate with teacher fixed to get (q_i-p_i)/T. Centre v and z separately. For fixed C classes and T much larger than both maximum absolute centred logits, expand exp(z_i/T) to obtain q_i=1/C+z_i/(CT)+O(T^-2). Subtract to get (z_i-v_i)/(CT^2)+O(T^-3). Integrate the leading gradient to identify centred squared error up to a constant.

**Resources.** Hinton pp. 2-3 secs. 2 and 2.1 Eqs. 2-4 for the chain rule and limiting loss.

**Figures.** Tabulate raw and scaled norms at T=1,2,8,32 for v=(2,0,-2), z=(1,-1,0).

**Boundaries.** Recall chain rule and KL direction. Affinity uses a fixed inverse scale. The compensation is asymptotic.
