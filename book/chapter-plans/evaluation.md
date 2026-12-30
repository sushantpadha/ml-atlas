---
title: "Model evaluation"
part: 7
tier: standard
status: reviewed
map-parent: scaling-after-chinchilla
question: "How can a benchmark result be made comparable?"
essence: "Specify dataset, prompt, sampling, tools, compute budget and scoring procedure."
graph-edges:
  needs: [scaling-after-chinchilla, generalisation]
  sameIdea:
    - { to: generalisation, why: "A test score is a sample mean and needs an error bar." }
    - { to: variance, why: "A benchmark score is a sample mean. Its error falls with the square root of the number of questions." }
research:
  pack: false
  sources: [mmluscores, errorbars, judge, helm]
---

## Topics

- same: The evaluation protocol
- noise: Standard errors and paired comparisons
- comparison: Comparing model reports
- judge: Model judges and task validity

## Old plan, to trim

Fix prompts, sampling, scoring and uncertainty. Contamination audits exposure.
