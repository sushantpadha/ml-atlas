---
title: "Double descent"
part: 1
tier: short
status: reviewed
map-parent: bias-variance-tradeoff
question: "Why can test error fall again as a model grows beyond interpolation?"
essence: "In some settings, test error peaks near interpolation and then falls as further capacity changes the fitted solution."
graph-edges:
  needs: [bias-variance-tradeoff]
  coveredBy: [generalisation]
  sameIdea:
    - { to: ridge, why: "A tiny penalty picks the smallest weights among all perfect fits." }
  generalises:
    - { to: bias-variance-tradeoff, why: "Tracking error past the interpolation threshold shows test error can fall again in the overparameterised regime rather than rising forever." }
research:
  pack: false
  sources: [belkin, nakkiran, ridgeless, loog]
---

## Topics

- peak: Beyond the interpolation threshold
- why: Why the peak sits at the threshold

## Old plan, to trim

Examine interpolation with growing feature count. Distinguish the simulation from a universal law.
