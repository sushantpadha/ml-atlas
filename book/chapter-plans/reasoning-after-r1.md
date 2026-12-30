---
title: "Reasoning after R1"
part: 7
tier: short
status: published
map-parent: r1-generation
question: "How should later reasoning models be compared?"
essence: "Later reasoning models let a mode, effort level or token budget set how long they reason, so a score belongs to a model together with that setting. Two systems can be compared only when the date, effort, attempts, tools and tester are stated and the score is read beside its token cost."
graph-edges:
  needs: [r1-generation]
  sameIdea:
    - { to: on-policy, why: "Several experts are merged into one model by distillation on the student's own samples.", source: kimik3 }
research:
  pack: false
  sources: [qwen3, glm5, kimik3, effort]
---

## Topics

- dial: Controlling reasoning length (main result)
- compare: Comparing scores at different efforts

## Left to other chapters

- r1-generation: the recipe under which reasoning grew longer
- test-time-compute: what extra tokens buy
- evaluation: the comparison protocol
- frontier-today: dated reports on current models
- on-policy: distilling on the student's own samples
