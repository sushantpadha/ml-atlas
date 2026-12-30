---
title: "Softmax regression"
part: 1
tier: full
status: reviewed
tour: true
map-parent: logistic
question: "How can a linear classifier choose among several classes?"
essence: "Compute one score per class, normalize their exponentials, and fit with cross-entropy."
graph-edges:
  needs: [logistic, cross-entropy, matmul]
  generalises:
    - { to: logistic, why: "Softmax regression extends binary logistic regression to any finite number of mutually exclusive classes.", source: d2lsoftmax }
research:
  pack: true
  sources: [bishop, d2lsoftmax, clip, blanchard-lse, blanc-rendle, softmax-bottleneck]
---

## Topics

- three: Probabilities for exclusive classes
- history: From statistical mechanics to neural networks
- map: Invariances of the softmax map
- derivations: Four derivations of the exponential form
- step: Cross-entropy and the log-partition function
- linear-fit: Fitting the linear model
- numerics: Stable evaluation by log-sum-exp
- large: Large output spaces
- rank: Rank limits of the output layer
- read: Confidence and the geometry of targets
- alternatives: Alternative output losses
- clip: Classes computed from data
- limits: Limits and open questions
- proof-hessian: Appendix: The bound on the Hessian
- proof-existence: Appendix: Existence of the maximum likelihood fit
- gumbel: Appendix: The Gumbel integral
- proof-sampled: Appendix: The sampled gradient under softmax proposals

## Old plan, to trim

- **Essence.** Softmax is the gradient of the log-sum-exp function. That one fact gives its convex loss, the error signal p - t, and the freedom to shift all scores together.
- **Question.** Why turn K scores into probabilities by exponentiating and normalising, and what does that choice commit you to?
- **Main result.** For the log-partition function A(s): its gradient is p and its Hessian is the covariance diag(p) - pp', with only the shift direction in the null space. Cross-entropy is then the target entropy plus a KL divergence, and is least at t = p. For a linear model the fitted probabilities match the label-weighted feature sums.
- **Sections.**
  1. Introduction and history: Boltzmann and Gibbs, Luce, McFadden, then Bridle's name for it.
  2. The softmax map and its invariances.
  3. Four derivations of the exponential form: maximum entropy, choice axiom, Gumbel noise, Gaussian classes.
  4. The log-partition function and cross-entropy: the main result.
  5. Fitting the linear model: moment matching, existence and separable data.
  6. Numerical evaluation by log-sum-exp.
  7. Large output spaces: hierarchical, sampled and noise-contrastive losses.
  8. Rank limits of the output layer.
  9. Confidence, label smoothing and neural collapse.
  10. Alternatives: independent sigmoids, squared loss and sparse maps.
  11. Classes computed from data, which leads to `infonce` and `clip`.
- **Appendix.** The bound of one half on the Hessian eigenvalues, the sampled-softmax correction, and the Gumbel integral.
- **Neighbours.** `attention` owns the entropy-regularised view, `temperature` the scale, and `infonce` candidate sampling.
