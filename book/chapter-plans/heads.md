---
title: "Multi-head attention"
part: 3
tier: full
status: reviewed
tour: true
map-parent: attention
question: "Why split attention into several heads?"
essence: "Separate learned projections let heads form different retrieval patterns. Their outputs are concatenated and projected."
graph-edges:
  needs: [attention, matmul, shapes]
  coveredBy: [block]
  sameIdea:
    - { to: low-rank, why: "Each head writes through a space only d_h wide." }
research:
  pack: false
  sources: [transformer, prunedheads]
---

## Topics

- corner: Convex mixtures of fixed values
- split: Head dimensions and computational cost
- mix: Output projection and rank
- need: The use of heads in trained models

## Old plan, to trim

Show why parallel lookups can select different features. Structured removes whole paths.
