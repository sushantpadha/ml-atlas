---
title: "RoPE"
part: 3
tier: standard
status: reviewed
map-parent: positions
question: "How can position enter attention scores through relative offsets?"
essence: "RoPE rotates query and key coordinates by position, making their dot product depend on relative position."
graph-edges:
  needs: [positions, attention]
  coveredBy: [positions]
  sameIdea:
    - { to: dot, why: "Turning both arrows by the same angle keeps their dot product." }
  replaced:
    - { to: positions, why: "Rotary position embeddings encode relative offsets directly in query-key dot products instead of adding fixed vectors once at the input.", source: rope }
research:
  pack: false
  sources: [rope]
---

## Topics

- mixed: Absolute positions in a relative relation
- turn: Rotating queries and keys
- prove: Scores depend only on the offset
- hold: Distance, length and implementation

## Old plan, to trim

Derive relative phase from query and key rotations. Long-context tests extrapolation.
