---
title: "Reward models"
part: 7
tier: standard
status: reviewed
map-parent: sft
question: "How can pairwise preferences guide response quality?"
essence: "A reward model gives each response a score, fitted so that the sigmoid of the difference between two scores predicts which one a judge prefers. Comparisons fix only differences within a prompt, and the score rewards whatever separates winners from losers in the data, including cues such as length."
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
- gap: The Bradley-Terry model (main result)
- trust: Identifiability and limits

## Left to other chapters

- rlhf: training a policy against the score, and overoptimisation
- dpo: fitting a policy to comparisons without a separate reward model
- logistic: the sigmoid, the log loss and separable data
- verifiers: scores learned from right and wrong answers
- constitutional: comparisons made by a model
