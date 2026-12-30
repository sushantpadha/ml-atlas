---
title: "State space models"
part: 3
tier: standard
status: reviewed
map-parent: null
question: "How can a sequence model carry history with a compact recurrent state?"
essence: "A state space model keeps a fixed-size summary of past inputs, updated by a rule that is linear in that state, so a whole training sequence can be evaluated in parallel and decoding needs constant memory. A state with finitely many values cannot copy arbitrary sequences longer than it can encode."
graph-edges:
  needs: [matmul]
  coveredBy: [linear-attention]
  sameIdea:
    - { to: linear-attention, why: "Both compress the past into a fixed state that each token updates linearly." }
    - { to: momentum, why: "Both keep a running sum that retains a fixed share of the old state at each step and adds the new input." }
research:
  pack: false
  sources: [s4, mamba]
---

## Topics

- glass: State and sequence history
- tank: The recurrence and its convolution
- select: Input-dependent updates and parallel scan (main result)
- limits: Storage and retention

## Left to other chapters

- linear-attention: the running state obtained from a factorised similarity
- hybrids: mixing state space layers with attention layers
- momentum: the momentum buffer as a filter of gradients
- kv-cache: what attention must store during decoding
