---
title: "Expectation-maximization"
part: 1
tier: standard
status: published
map-parent: k-means
question: "How can we fit a latent-variable model when assignments are unknown?"
essence: "Expectation-maximization fits a model with hidden variables by alternately computing the posterior of the hidden values under the current parameters and refitting the parameters with those probabilities as weights. No exact iteration lowers the likelihood of the observed data, but the limit can be a poor local maximum or a saddle point, and some mixture likelihoods have no maximum."
graph-edges:
  needs: [mle, expectation, kl]
  sameIdea:
    - { to: kl, why: "The gap between the bound and the likelihood is a KL divergence." }
  generalises:
    - { to: k-means, why: "For a Gaussian mixture with a shared spherical variance that goes to zero, each responsibility becomes a choice of the nearest mean, and EM becomes k-means.", source: bishop }
research:
  pack: false
  sources: [bishop, restem, kingma-welling]
---

## Topics

- album: Mixtures with unknown assignments
- shares: Responsibilities and weighted means
- floor: Why the likelihood cannot fall (main result)
- hidden: Intractable and sampled posteriors

## Left to other chapters

- k-means: hard assignments to centres
- kl: the divergence and why it is nonnegative
- vae: a learned approximation to the posterior
- moe: experts weighted by a router
