---
title: "Reasoning after R1"
part: 7
tier: short
status: reviewed
map-parent: r1-generation
question: "How should later reasoning models be compared?"
essence: "Date each system and compare documented training, inference budget, tool use and evaluation conditions."
graph-edges:
  needs: [r1-generation]
  sameIdea:
    - { to: on-policy, why: "Several experts are merged into one model by distillation on the student's own samples." }
research:
  pack: false
  sources: [qwen3, glm5, kimik3, effort]
---

## Topics

- dial: Controlling reasoning length
- compare: Comparing scores at different efforts

## Old plan, to trim

Compare dated recipes at stated budgets. Frontier-today broadens the model set.
