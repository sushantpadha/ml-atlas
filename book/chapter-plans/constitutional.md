---
title: "Constitutional methods"
part: 7
tier: standard
status: reviewed
map-parent: rlhf
question: "How can written principles supply training feedback?"
essence: "Constitutional AI has a model revise its own harmful answers under written principles and judge pairs of answers against them, so these judgments replace human harmlessness labels. The developer's tests found the result less harmful, though not under matching conditions, and the judge can only be as good as its reading of the principles."
graph-edges:
  needs: [sft, rlhf]
  coveredBy: [rlhf]
  sameIdea:
    - { to: soft-labels, why: "The judge's probability is a target that carries doubt, as in distillation." }
research:
  pack: false
  sources: [cai, saunders-critique]
---

## Topics

- rules: Written principles in place of labels
- stages: Critique, revision and AI comparisons (main result)
- soft: Soft labels and clamping
- whose: Evidence and limits

## Left to other chapters

- rlhf: the preference model and reinforcement learning stage
- sft: fine-tuning on the revised answers
- reward-models: the comparison loss
- soft-labels: probabilities used as targets
- chain-of-thought: reasoning in writing before answering
