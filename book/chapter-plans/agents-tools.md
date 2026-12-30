---
title: "Agents and tool use"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "How does a language model act beyond one text response?"
essence: "A controller lets the model select tools, observe results and decide subsequent actions within a task loop."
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
- steps: Success over many steps
- trust: Indirect prompt injection

## Old plan, to trim

Trace action, observation and failure propagation. Evaluation must specify available tools.
