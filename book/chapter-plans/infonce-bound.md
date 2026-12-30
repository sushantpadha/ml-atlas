---
title: "What does the InfoNCE bound measure?"
part: 4
tier: standard
status: reviewed
map-parent: infonce
question: "Which part of the gap between InfoNCE and mutual information can a better score close?"
essence: "The number of candidates sets one gap and the error of the score sets another."
graph-edges:
  needs: [infonce, kl]
  coveredBy: [infonce]
research:
  pack: false
  sources: [cpc, poole, tschannen, ash, mcallester, song-ermon, arora-contrastive]
---

## Topics

- gaps: Two gaps in the information bound
- monotonicity: Monotonicity for the optimal critic
- experiment: Testing the list length with known densities
- linear: Information and linear prediction
- limits: Limits of information estimates and representation tests
