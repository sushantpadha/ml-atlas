---
title: "Learning rate decay"
part: 0
tier: full
status: reviewed
tour: true
map-parent: warmup
question: "Why lower the learning rate later in training?"
essence: "Smaller late steps let parameters refine a solution after larger steps made initial progress."
graph-edges:
  needs: [sgd, warmup]
  coveredBy: [sgd]
research:
  pack: false
  sources: [mml]
---

## Topics

- floor: The floor left by a constant step
- too-fast: Why the steps must not fall too fast
- best-schedule: The best schedule for a noisy quadratic
- schedules: Schedules for a fixed horizon
- practice: Scope and interactions

## Old plan, to trim

Compare late step sizes after warmup. Keep learning-rate decay distinct from AdamW weight decay.
