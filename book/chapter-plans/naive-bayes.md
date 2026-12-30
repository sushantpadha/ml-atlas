---
title: "Naive Bayes"
part: 1
tier: standard
status: reviewed
map-parent: discriminative-generative
question: "How can we classify using simple class-conditional feature counts?"
essence: "Assume features are conditionally independent given the class and compare class posterior probabilities."
graph-edges:
  needs: [discriminative-generative, bayes]
  sameIdea:
    - { to: logistic, why: "Both score with a weighted sum of features. One counts its weights and the other descends to them." }
research:
  pack: false
  sources: [cs229, bishop, ngjordan, niculescu05]
---

## Topics

- words: Classification by counting words
- zero: Smoothing and the linear score
- twice: Correlated features are counted twice
- next: Event models and word order

## Old plan, to trim

Add word evidence under conditional independence. Address unseen words before comparing logistic scores.
