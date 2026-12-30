---
title: "Decoupled distillation"
part: 5
tier: standard
status: reviewed
map-parent: families
question: "Why separate the true class from the others?"
essence: "Weight confidence in the label separately from the distribution over wrong classes."
graph-edges:
  needs: [families]
  coveredBy: [soft-labels]
  fixes:
    - { to: soft-labels, why: "Separating target and non-target KL terms reveals that standard logit distillation entangles them by target confidence.", source: dkd }
research:
  pack: false
  sources: [dkd]
---

## Topics

- weight: The weight on wrong classes
- partition: Splitting the divergence at the label
- three: A three-class example
- decouple: Independent weights

## Appendix

- convexity: Convexity after reweighting the conditional loss

## Old plan, to trim

**Core.** The teacher can be most confident on examples where its ranking of wrong classes is useful. Ordinary KL downweights precisely that ranking as target confidence rises. Separating two terms makes the weighting explicit.

**Form.** Light. Derive the partition on three classes.

**Math.** Let p,q denote teacher and student, t the label. Factor each non-target mass as (1-p_t) times its conditional probability, likewise for q. Expand forward KL into binary KL on t versus rest plus (1-p_t) times conditional KL. Assume positive residual masses. Replace coefficients by alpha and beta to define DKD.

**Resources.** [dkd](https://arxiv.org/pdf/2203.08679) p. 3 sec. 3.1 Eqs. 1-6 for the identity, p. 5 Eq. 7 and Algorithm 1 for the new objective.

**Figures.** Hold conditional odds fixed while p_t rises from .5 to .99 and plot both coefficients.

**Boundaries.** Recall soft-labels. Renormalise the wrong classes. Independent weights generally change the objective.
