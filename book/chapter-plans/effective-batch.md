---
title: "Effective batch and contrastive negatives"
part: 6
tier: full
status: reviewed
tour: true
map-parent: accumulation
question: "When does a larger effective batch enlarge the CLIP similarity matrix?"
essence: "Only a loss computed jointly across examples can use the extra cross-microbatch negatives."
graph-edges:
  needs: [accumulation, clip]
  coveredBy: [precision]
  sameIdea:
    - { to: checkpointing, why: "Both run the encoder twice so that activations need not be stored for the whole batch." }
research:
  pack: false
  sources: [gradcache, openclip, clip]
---

## Topics

- blocks: Negatives under gradient accumulation
- split: Gradient caching
- price: Computational cost
- choose: Alternatives and when to use them

## Old plan, to trim

Count visible CLIP candidates separately from examples per update. Experiment fixes both.
