---
title: "On-policy distillation"
part: 5
tier: standard
status: reviewed
map-parent: sequence-kd
question: "Who chooses the prefixes during training?"
essence: "Let the student generate prefixes and ask the teacher about the states the student visits."
graph-edges:
  needs: [sequence-kd]
research:
  pack: false
  sources: [gkd, minillm]
---

## Topics

- drift: Prefixes absent from training
- objective: The mixed objective
- branch: One rollout in full
- sampling: The omitted sampling gradient
- evidence: Evidence and cost

## Old plan, to trim

**Core.** A student visits prefixes missing from the reference set as soon as it makes a different choice. Querying the teacher at those prefixes trains recovery where the student needs it.

**Form.** Heavy. Trace one off-reference branch and the update that follows.

**Math.** Draw a complete trajectory from the current student with probability lambda, otherwise use data. Average per-token divergences between teacher and student on those prefixes over valid positions with aligned vocabularies. Treat sampled tokens as fixed during the update. Show the two endpoints and identify the omitted derivative through the sampling law.

**Resources.** GKD pp. 3-4 sec. 3.1 Eqs. 2-4 and Algorithm 1 for the mixture and stop-gradient treatment.

**Figures.** Overlay visited nodes on the sequence-kd tree and mark teacher queries after divergence.

**Boundaries.** Separate reverse-kl's choice of divergence from prefix sampling. The teacher still supplies distributions even on student rollouts.
