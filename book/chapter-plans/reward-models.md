---
title: "Reward models"
part: 7
tier: standard
status: reviewed
map-parent: sft
question: "How can pairwise preferences guide response quality?"
essence: "A reward model learns to score preferred responses above rejected ones from comparison data."
graph-edges:
  needs: [sft]
  coveredBy: [rlhf]
  sameIdea:
    - { to: metric-learning, why: "Both learn a scale from comparisons and never see an absolute value." }
    - { to: logistic, why: "A comparison is a yes or no label on the difference between two scores." }
research:
  pack: false
  sources: [instructgpt, christiano17, lengthbias]
---

## Topics

- judge: Learning from comparisons
- gap: The Bradley-Terry model
- trust: Identifiability and limits

## Old plan, to trim

Convert preference gaps into pair probabilities. RLHF uses the resulting score.
