---
title: "Forward and reverse KL"
part: 5
tier: standard
status: reviewed
map-parent: sequence-kd
question: "Whose mistakes get the most weight?"
essence: "The first distribution in KL determines which outcomes contribute most often to the expectation."
graph-edges:
  needs: [kl, sequence-kd]
  coveredBy: [on-policy]
research:
  pack: false
  sources: [gkd, minillm]
---

## Topics

- forced: Two directions of KL
- support: Support conditions
- candidates: A worked comparison
- entropy: The entropy term and logit gradients
- limits: Evidence and limits

## Old plan, to trim

**Core.** With limited capacity a student may have to choose between missing teacher mass and putting mass where the teacher assigns almost none. Reversing KL changes which error dominates.

**Form.** Light. Evaluate two restricted candidates on three outcomes.

**Math.** Write forward KL as E_p log(p/q) and reverse as E_q log(q/p), with p the teacher. Compare p=(.49,.02,.49) with q=(.33,.34,.33) and (.97,.02,.01). Show the support condition for each finite divergence and the common optimum if q can equal p. Reverse KL includes student entropy.

**Resources.** [gkd](https://arxiv.org/pdf/2306.13649) p. 3 sec. 2 before Eq. 1 and pp. 4-5 choice of divergence for orientation and capacity limits.

**Figures.** Tabulate per-outcome contributions and totals for both candidates.

**Boundaries.** Recall KL as excess expected log loss. Keep prefixes fixed. Mode seeking is a tendency under constraints, not a universal theorem.
