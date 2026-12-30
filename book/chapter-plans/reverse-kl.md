---
title: "Forward and reverse KL"
part: 5
tier: standard
status: reviewed
map-parent: sequence-kd
question: "Whose mistakes get the most weight?"
essence: "Forward KL averages the log ratio under the teacher and penalises a student that misses tokens the teacher produces, while reverse KL averages under the student and penalises tokens the teacher avoids. Both are zero only when the two distributions agree, so the direction matters when the student cannot represent the teacher."
graph-edges:
  needs: [kl, gpt]
  coveredBy: [on-policy]
research:
  pack: false
  sources: [gkd, minillm]
---

## Topics

- forced: Two directions of KL
- support: Support conditions (main result)
- candidates: A worked comparison
- entropy: The entropy term and logit gradients
- limits: Evidence and limits

## Left to other chapters

- kl: the divergence and its properties
- cross-entropy: direction and support when fitting a model
- on-policy: which prefixes the student is trained on
- sequence-kd: matching distributions over whole strings
