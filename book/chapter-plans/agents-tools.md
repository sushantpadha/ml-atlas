---
title: "Agents and tool use"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "How does a language model act beyond one text response?"
essence: "An agent is a loop in which a program runs the actions that a language model writes and appends the results to the model input. A task of n steps that fail independently and unnoticed, each succeeding with probability p, succeeds with probability p to the power n, and text returned by a tool may carry instructions that the model obeys."
graph-edges:
  needs: [gpt]
  coveredBy: [long-context]
  sameIdea:
    - { to: kv-cache, why: "An agent reads its whole transcript before every step. The cache of the unchanged prefix makes that affordable." }
research:
  pack: false
  sources: [react, timehorizon, injection, toolformer, hierarchy, adaptiveattack, searchr1]
---

## Topics

- loop: The agent loop
- react: Reasoning between actions
- steps: Success over many steps (main result)
- trust: Indirect prompt injection

## Left to other chapters

- chain-of-thought: reasoning written before an answer, without actions
- rag: retrieving passages and testing whether they support the answer
- kv-cache: reusing the computation for an unchanged prefix
- rlvr: training with rewards for answers that a program can check
