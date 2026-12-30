---
title: "State space models"
part: 3
tier: standard
status: reviewed
map-parent: null
question: "How can a sequence model carry history with a compact recurrent state?"
essence: "A learned state update compresses past inputs, and structured versions support parallel training scans."
graph-edges:
  needs: [rnn, matmul]
  coveredBy: [linear-attention]
  sameIdea:
    - { to: linear-attention, why: "Both compress the past into a fixed state that each token updates linearly." }
    - { to: momentum, why: "A leaky running sum with a fixed share kept per step." }
research:
  pack: false
  sources: [s4, mamba]
---

## Topics

- glass: State and sequence history
- tank: The recurrence and its convolution
- select: Input-dependent updates and parallel scan
- limits: Storage and retention

## Old plan, to trim

Unroll a linear recurrence into a filter. Contrast input-dependent state updates.
