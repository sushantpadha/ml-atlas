---
title: "Interpretability"
part: 7
tier: standard
status: published
map-parent: null
question: "What can internal measurements tell us about model behavior?"
essence: "A probe shows that a property can be computed from the activations of a network, and an intervention shows that the output depends on what was changed, on the inputs that were tried. Neither proves an explanation complete, and nor do the directions that a sparse autoencoder proposes for testing."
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
- cause: Interventions and activation patching (main result)
- features: Superposition and sparse autoencoders
- limits: What the evidence does not show

## Left to other chapters

- linear: fitting a linear predictor
- lasso: why an absolute penalty sets coefficients to zero
- autoencoders: codes learned by reconstructing the input
- attention: what attention weights do and do not identify
- chain-of-thought: whether a written explanation shows what decided the answer
