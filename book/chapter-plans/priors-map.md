---
title: "Priors and MAP"
part: 0
tier: standard
status: planned
map-parent: bayes
question: "How does a prior affect a fitted parameter?"
essence: "MAP maximizes likelihood times prior, adding the negative log prior to the loss."
graph-edges:
  needs: [bayes, mle]
  coveredBy: [cross-entropy]
research:
  pack: false
  sources: [mml]
---

## Old plan, to trim

Derive a posterior mode and link a Gaussian prior to ridge. Keep posterior uncertainty separate.
