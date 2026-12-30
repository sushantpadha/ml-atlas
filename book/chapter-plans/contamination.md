---
title: "Benchmark contamination"
part: 7
tier: standard
status: reviewed
map-parent: evaluation
question: "Why can a held-out benchmark still overstate generalisation?"
essence: "Training data may contain test items or near duplicates, so audit overlap and use fresh evaluations."
graph-edges:
  needs: [evaluation, pretraining-data]
  coveredBy: [evaluation]
  sameIdea:
    - { to: generalisation, why: "A test measures generalisation only if the model has not seen it. Here the leak comes from the web." }
research:
  pack: false
  sources: [gsm1k, rephrased, livecodebench, gpt4]
---

## Topics

- seen: Public benchmarks in training data
- mix: Mixed scores and overlap filters
- fresh: Fresh test questions

## Old plan, to trim

Test exact and paraphrased overlap. Generalisation requires credible held-out data.
