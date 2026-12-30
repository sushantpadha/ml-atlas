---
title: "Nearest neighbours"
part: 1
tier: standard
status: published
map-parent: kernels
question: "How can we predict without fitting model parameters?"
essence: "A nearest neighbour method predicts from the stored examples closest to a query under a distance chosen in advance, and fits no parameters. With unlimited data the error of copying the single closest label is at most twice the smallest error any classifier can achieve, but with finitely many examples the result depends on the distance and grows costly in high dimensions."
graph-edges:
  needs: [dot, expectation]
  sameIdea:
    - { to: kernel-regression, why: "One fixes the number of voters and the other fixes the width of the window." }
research:
  pack: false
  sources: [bishop, coverhart, knnlm, esl, beyer99]
---

## Topics

- vote: The nearest neighbour rule
- history: From a vote to an error bound
- twice: The large-sample error (main result)
- distance: The choice of distance
- memory: An external memory for a language model
- cost: Cost and high dimensions

## Appendix

- appendix-proof: the nearest example converges to the query

## Left to other chapters

- kernel-regression: weighting stored examples by closeness
- metric-learning: learning the distance
- rag: retrieving passages for a language model
- metrics: recall among the closest items
