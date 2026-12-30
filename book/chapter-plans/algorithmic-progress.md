---
title: "Algorithmic progress"
part: 7
tier: standard
status: reviewed
map-parent: training-compute
question: "Can the same capability require less compute over time?"
essence: "Better algorithms, data and training recipes can reduce compute needed for a fixed measured result."
graph-edges:
  needs: [training-compute, scaling-after-chinchilla]
  coveredBy: [training-compute]
  sameIdea:
    - { to: patient, why: "A small model trained by a larger one looks efficient because the teacher's compute is not counted." }
research:
  pack: false
  sources: [efficiency, algoprogress, epochtrends]
---

## Topics

- again: Compute needed for a fixed result
- shift: A better recipe as a shift of the loss curve
- doubt: Why the rate is hard to measure

## Old plan, to trim

Hold quality fixed while comparing resource needs. Distinguish hardware gains.
