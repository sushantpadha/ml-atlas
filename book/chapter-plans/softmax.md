---
title: "Softmax regression"
part: 1
tier: full
status: published
tour: true
map-parent: logistic
question: "Why turn K scores into probabilities by exponentiating and normalising, and what does that choice commit you to?"
essence: "Softmax regression gives K exclusive classes probabilities proportional to the exponentials of their linear scores and fits them by cross-entropy, a convex problem whose gradient in each score is the predicted probability minus the target. Only differences between scores matter, and the probabilities compare only the classes that were listed."
graph-edges:
  needs: [logistic, cross-entropy, matmul]
  generalises:
    - { to: logistic, why: "The softmax function is a multiclass generalisation of the logistic sigmoid. With two classes it is the sigmoid of the difference of the two scores.", source: bishop }
research:
  pack: true
  sources: [bishop, d2lsoftmax, clip, blanchard-lse, blanc-rendle, softmax-bottleneck]
---

## Topics

- three: Probabilities for exclusive classes
- history: From statistical mechanics to neural networks
- map: Invariances of the softmax map
- derivations: Four derivations of the exponential form
- step: Cross-entropy and the log-partition function (main result)
- linear-fit: Fitting the linear model
- numerics: Stable evaluation by log-sum-exp
- large: Large output spaces
- rank: Rank limits of the output layer
- read: Confidence and the geometry of targets
- alternatives: Alternative output losses
- clip: Classes computed from data
- limits: Limits and open questions

## Appendix

- proof-hessian: The bound on the Hessian
- proof-existence: Existence of the maximum likelihood fit
- gumbel: The Gumbel integral
- proof-sampled: The sampled gradient under softmax proposals

## Left to other chapters

- logistic: two classes, and calibration
- cross-entropy: what the cross-entropy loss measures
- attention: softmax over keys as the maximiser of score plus entropy
- temperature: the gradient and limits at a temperature
- infonce: the position of a true partner among candidates as the class
- online-softmax: one-pass evaluation of the softmax
- soft-labels: a teacher's probabilities as targets
- zero-shot: class rows computed from text
