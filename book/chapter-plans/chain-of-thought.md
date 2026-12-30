---
title: "Chain of thought"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "Why can intermediate reasoning text change a model's answer?"
essence: "Intermediate steps give the model more tokens to carry out a multi-step computation before answering."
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
- tape: Written tokens as memory and depth
- trust: What the written reasons establish

## Old plan, to trim

Compare direct and worked answers. Traces covers training on generated steps.
