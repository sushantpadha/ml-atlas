---
title: "Constitutional methods"
part: 7
tier: standard
status: reviewed
map-parent: rlhf
question: "How can written principles supply training feedback?"
essence: "A model critiques or revises responses against stated principles, and those judgments can train the policy."
graph-edges:
  needs: [sft]
  coveredBy: [rlhf]
  sameIdea:
    - { to: soft-labels, why: "The judge's probability is a target that carries doubt, as in distillation." }
research:
  pack: false
  sources: [cai, saunders-critique]
---

## Topics

- rules: Written principles in place of labels
- stages: Critique, revision and AI comparisons
- soft: Soft labels and clamping
- whose: Evidence and limits

## Old plan, to trim

Trace critique, revision and preference generation. SFT fits revised answers.
