---
title: "On-policy distillation"
part: 5
tier: standard
status: published
map-parent: sequence-kd
question: "Who chooses the prefixes during training?"
essence: "On-policy distillation samples strings from the current student and moves its next-token distribution toward the teacher's at every prefix of them, so the student is corrected where it actually goes. It needs a student whose output is already sensible, and it leaves out the part of the gradient that comes from how the sampling depends on the student."
graph-edges:
  needs: [sequence-kd]
  fixes:
    - { to: sequence-kd, why: "A student trained on fixed strings gets no target after a prefix they do not contain, yet at test time it writes such prefixes itself. Sampling from the student and asking the teacher there supplies the targets." }
research:
  pack: false
  sources: [gkd, minillm]
---

## Topics

- drift: Prefixes absent from training
- objective: The mixed objective (main result)
- branch: One rollout in full
- sampling: The omitted sampling gradient
- evidence: Evidence and cost

## Left to other chapters

- sequence-kd: training on strings the teacher chose
- reverse-kl: which divergence to use at each prefix
- policy-gradients: the gradient through sampled actions
- soft-labels: matching a teacher's distribution
