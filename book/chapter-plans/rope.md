---
title: "RoPE"
part: 3
tier: standard
status: reviewed
map-parent: positions
question: "How can position enter attention scores through relative offsets?"
essence: "RoPE rotates each pair of query and key coordinates by an angle proportional to the token's position, so their dot product depends on the two positions only through the offset, for any content. This alone gives nearby tokens no extra weight and promises nothing at offsets longer than those seen in training."
graph-edges:
  needs: [positions, attention]
  coveredBy: [positions]
  sameIdea:
    - { to: dot, why: "Turning both arrows by the same angle keeps their dot product." }
  replaced:
    - { to: positions, why: "RoPE puts position into the query-key dot product, so the score depends on the offset, instead of adding a position vector to each token at the input.", source: rope }
research:
  pack: false
  sources: [rope]
---

## Topics

- mixed: Absolute positions in a relative relation
- turn: Rotating queries and keys
- prove: Scores depend only on the offset (main result)
- hold: Distance, length and implementation

## Left to other chapters

- positions: why order must be supplied, and added position vectors
- scaling: the divisor by the square root of the head width
- long-context: remedies for inputs longer than the training length
- mla: keeping position in a separate small key when keys share a latent
- kv-cache: storing keys between decoding steps
