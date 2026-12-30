---
title: "Decision trees"
part: 1
tier: standard
status: reviewed
map-parent: recipe
question: "How can a model make predictions with nested feature tests?"
essence: "Split examples recursively by feature rules, then predict from the examples in each leaf."
graph-edges:
  needs: [recipe]
research:
  pack: false
  sources: [bishop, esl, tabular]
---

## Topics

- question: Splitting on a single feature
- greedy: Greedy growth and pruning
- shape: Expressiveness, invariance and variance
- modern: Hard splits, soft routing and tabular data

## Old plan, to trim

Score local splits by error reduction. Boosting combines successive trees.
