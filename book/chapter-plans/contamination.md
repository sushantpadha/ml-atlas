---
title: "Benchmark contamination"
part: 7
tier: standard
status: reviewed
map-parent: evaluation
question: "Why can a held-out benchmark still overstate generalisation?"
essence: "A benchmark score can overstate performance on new questions when test questions leaked into training, and the score alone cannot say by how much. A search for copied runs of words misses paraphrases, while newly written or later-dated questions of matched difficulty test the model without access to its training data."
graph-edges:
  needs: [evaluation]
  coveredBy: [evaluation]
  sameIdea:
    - { to: generalisation, why: "A test measures generalisation only if the model has not seen it. Here the leak comes from the web." }
    - { to: pretraining-data, why: "Both look for copies through the runs of words that two texts share. MinHash compares whole pages, and the search for leaks looks for any one run of a test question." }
research:
  pack: false
  sources: [gsm1k, rephrased, livecodebench, gpt4]
---

## Topics

- seen: Public benchmarks in training data
- mix: Mixed scores and overlap filters (main result)
- fresh: Fresh test questions

## Left to other chapters

- evaluation: protocols, standard errors and choosing the best of many
- pretraining-data: finding and removing near copies in a corpus
- generalisation: why test examples are held out from every choice
