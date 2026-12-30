---
title: "Expectation-maximization"
part: 1
tier: standard
status: reviewed
map-parent: k-means
question: "How can we fit a latent-variable model when assignments are unknown?"
essence: "Alternate estimating latent assignments under current parameters and maximizing expected complete-data log likelihood."
graph-edges:
  needs: [mle, expectation]
  sameIdea:
    - { to: kl, why: "The gap between the bound and the likelihood is a KL divergence." }
research:
  pack: false
  sources: [bishop, restem, kingma-welling]
---

## Topics

- album: Mixtures with unknown assignments
- shares: Responsibilities and weighted means
- floor: Why the likelihood cannot fall
- hidden: Intractable and sampled posteriors

## Old plan, to trim

Alternate responsibilities and parameter fits. Keep latent likelihood distinct from k-means distortion. Build the Gaussian mixture from its generative assumptions, one at a time, as the owner's notes do.
