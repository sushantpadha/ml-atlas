---
title: "Naive Bayes"
part: 1
tier: standard
status: published
map-parent: discriminative-generative
question: "How can we classify using simple class-conditional feature counts?"
essence: "Naive Bayes assumes that the features are independent given the class, so every probability it needs can be estimated by counting, and for binary features its log odds are linear. Features that repeat one another are then counted as separate evidence, which pushes its probabilities towards 0 and 1."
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
- zero: Smoothing and the linear score (main result)
- twice: Correlated features are counted twice
- next: Event models and word order

## Left to other chapters

- discriminative-generative: sample efficiency against logistic regression
- logistic: fitting the linear score to the labels, and calibration
- softmax: turning K scores into probabilities
- priors-map: smoothing as a prior on the frequencies
- gpt: predicting each token from the ones before it
