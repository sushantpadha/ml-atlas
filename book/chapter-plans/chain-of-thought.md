---
title: "Chain of thought"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "Why can intermediate reasoning text change a model's answer?"
essence: "A direct answer gets a fixed amount of computation, while written intermediate steps are fed back as input, so a calculation can continue through them. In large models this raised accuracy on multi-step problems considerably, but the steps need not describe what decided the answer."
graph-edges:
  needs: [gpt]
  coveredBy: [test-time-compute]
  sameIdea:
    - { to: rnn, why: "Both carry a running state from step to step. Here the state is text you can read." }
    - { to: traces, why: "Working written by a large model becomes training text for a smaller one." }
research:
  pack: false
  sources: [cot, unfaithful, scratchpad, gsm8k, ling17, kojima22, pfau24]
---

## Topics

- blurt: Answering with and without intermediate steps
- tape: Written tokens as memory and depth (main result)
- trust: What the written reasons establish

## Left to other chapters

- self-consistency: sampling several chains and taking a vote
- test-time-compute: dividing a compute budget
- search: branching over partial solutions
- o1-generation: models trained to reason at length
- traces: training on written steps
