---
title: "Read the TinyCLIP paper"
part: 8
tier: full
status: done
tour: true
map-parent: tour
question: "Which experiment supports each design choice?"
essence: "TinyCLIP shrinks both CLIP encoders while changing the training loss, the starting weights and the schedule of cuts, so its final accuracy cannot say which change helped. Its ablations of one or two epochs come closest to testing each change alone, but their gains have different baselines and cannot be added."
graph-edges:
  needs: [stages, noise]
  makesPractical:
    - { to: clip, why: "TinyCLIP shrinks both of CLIP's encoders and keeps its dot-product scoring, so a model needs fewer parameters and less arithmetic to run.", source: tiny }
research:
  pack: false
  sources: [tiny, tiny-supp, clipkd, softloss]
---

## Topics

- question: Three changes at once
- recipe: What the three ingredients are
- evidence: One comparison per decision (main result)
- temperature: Where the factor 50 came from
- judge: Read the headline last

## Left to other chapters

- affinity: the loss, its gradient and why the targets come from a teacher
- inheritance: how weights are chosen and copied
- stages: why the size falls in steps, and how to compare schedules at equal cost
- clip-kd: feature matching against distribution matching
- repository: what the released training code runs
- noise: captions that also fit an image
