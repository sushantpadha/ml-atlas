---
title: "Model evaluation"
part: 7
tier: standard
status: published
map-parent: scaling-after-chinchilla
question: "How can a benchmark result be made comparable?"
essence: "A benchmark score belongs to a model together with its prompt, inference settings, tools and scoring rule, so two scores compare models only when these are held fixed. A finite set of independent questions still leaves sampling error, which for two models tested on the same questions comes from their differences question by question."
graph-edges:
  needs: [generalisation]
  sameIdea:
    - { to: generalisation, why: "A test score is a sample mean and needs an error bar." }
    - { to: variance, why: "A benchmark score is a sample mean. Its error falls with the square root of the number of questions." }
research:
  pack: false
  sources: [mmluscores, errorbars, judge, helm]
---

## Topics

- same: The evaluation protocol
- noise: Standard errors and paired comparisons (main result)
- comparison: Comparing model reports
- judge: Model judges and task validity

## Left to other chapters

- contamination: test questions that leaked into training
- generalisation: training, validation and test sets, and reuse of a validation set
- monte-carlo: the standard error of a mean and its normal interval
- metrics: top-1 accuracy and recall at K
- emergence: how the scoring rule shapes a scaling curve
- frontier-today: reading dated reports on current models
- reasoning-after-r1: how reasoning effort is set and budgeted
