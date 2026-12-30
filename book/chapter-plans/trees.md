---
title: "Decision trees"
part: 1
tier: standard
status: published
map-parent: recipe
question: "How can a model make predictions with nested feature tests?"
essence: "A decision tree predicts by nested tests on single features and returns a constant in each region that they select. It is grown greedily, each split being the one that lowers the training loss most at that step, so it can miss features that matter only together, and a small change in the data can change the whole tree."
graph-edges:
  needs: [recipe]
research:
  pack: false
  sources: [bishop, esl, tabular]
---

## Topics

- question: Splitting on a single feature
- greedy: Greedy growth and pruning (main result)
- shape: Expressiveness, invariance and variance
- modern: Hard splits, soft routing and tabular data

## Left to other chapters

- boosting: sums of small trees
- bias-variance-tradeoff: what tree size trades
- variance: the variance of an average of correlated predictors
- nearest-neighbours: predicting from close stored examples
- attention: a lookup that weights every entry smoothly
- moe: a learned router to a few experts
