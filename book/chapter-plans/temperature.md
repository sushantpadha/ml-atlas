---
title: "Temperature"
part: 4
tier: full
status: published
tour: true
map-parent: infonce
question: "Why does the same ranking give different gradients?"
essence: "Dividing the scores by a temperature before a softmax keeps their ranking and changes both the probabilities and the gradient. As the temperature falls towards zero, the gradient vanishes when the target alone scores highest and grows without bound when another candidate outscores it."
graph-edges:
  needs: [infonce]
  sameIdea:
    - { to: kernel-regression, why: "With a Gaussian kernel the regression weights are a softmax of negative squared distances, and the squared width plays the part of the temperature." }
    - { to: scaling, why: "Both divide scores by a constant before a softmax. Attention takes the root of the head width to control the variance of the scores, and a contrastive loss tunes or learns the constant." }
    - { to: decoder-sampling, why: "Both divide scores before a softmax to set how sharp it is. In sampling this changes only which token is drawn, while in training it also changes the gradient." }
research:
  pack: false
  sources: [simclr, clip, wang-liu]
---

## Topics

- sharpness: The gradient at a given temperature
- limits: Small and large temperatures (main result)
- choose: Choosing or learning the temperature

## Left to other chapters

- infonce: the contrastive loss and its optimal score
- soft-labels: what a softened teacher distribution carries
- t-squared: the squared temperature factor in distillation
- affinity: the temperature used to match a teacher's softmaxes
- paper: where TinyCLIP's inverse temperature of 50 came from
- decoder-sampling: temperature when sampling tokens
- logistic: calibration and how to repair it
