---
title: "Interpretability"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "What can internal measurements tell us about model behavior?"
essence: "Probes and interventions can test hypotheses about internal features, but correlation alone does not establish cause."
graph-edges:
  needs: [mlp, attention]
  sameIdea:
    - { to: linear, why: "A linear probe is this model fitted on frozen network features." }
    - { to: lasso, why: "A sparse autoencoder uses the same penalty to keep only a few features active." }
    - { to: autoencoders, why: "A sparse autoencoder has a code that is longer than the input, with only a few entries active." }
research:
  pack: false
  sources: [controltasks, rome, monosemantic, linearprobes, causalmediation, amnesic, patchillusion, toymodels, saefeatures]
---

## Topics

- inside: What an explanation must establish
- probe: Linear probes and control tasks
- cause: Interventions and activation patching
- features: Superposition and sparse autoencoders
- limits: What the evidence does not show

## Old plan, to trim

Separate probe evidence from intervention effects. Connect to linear classifiers.
