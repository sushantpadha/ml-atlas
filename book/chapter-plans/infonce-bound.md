---
title: "What does the InfoNCE bound measure?"
part: 4
tier: standard
status: reviewed
map-parent: infonce
question: "Which part of the gap between InfoNCE and mutual information can a better score close?"
essence: "When the negatives are drawn independently from the marginal, log K minus the expected InfoNCE loss over K candidates is a lower bound on the mutual information of the pair. A better score can close only the part of the shortfall that comes from its errors, while the data and K fix the rest."
graph-edges:
  needs: [infonce, kl]
  coveredBy: [infonce]
research:
  pack: false
  sources: [cpc, poole, tschannen, ash, mcallester, song-ermon, arora-contrastive]
---

## Topics

- gaps: Two gaps in the information bound (main result)
- monotonicity: Monotonicity for the optimal critic
- experiment: Testing the list length with known densities
- linear: Information and linear prediction
- limits: Limits of information estimates and representation tests

## Left to other chapters

- infonce: the sampling experiment and the optimal score
- kl: the divergence and why it is never negative
- representation: linear probing
- moco: accuracy against the length of a queue
- noise: correcting the sampler for negatives of the same class
