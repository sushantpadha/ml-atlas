---
title: "Mixed precision"
part: 6
tier: full
status: reviewed
tour: true
map-parent: null
question: "How does reduced precision fit larger training runs on a small GPU?"
essence: "Mixed precision runs large matrix products with 16-bit inputs and keeps in 32 bits what would be lost in 16, such as the small optimiser steps added to stored weights and long sums. It halves the bytes of whatever is shortened, so training memory nearly halves only when activations dominate it."
graph-edges:
  needs: [matmul, memory]
  coveredBy: [ptq]
research:
  pack: false
  sources: [mixed, torchamp, ampere, t4]
---

## Topics

- history: Why shorten numbers
- bits: Range and precision in 16 bits
- vanish: Rounding small updates (main result)
- saves: Memory and time saved
- use: Choosing a format
- limits: Limits

## Left to other chapters

- formats: how floating point numbers are laid out
- loss-scaling: keeping small gradients from rounding to zero
- tensor-cores: the matrix units and the formats they accept
- checkpointing: saving activation memory by recomputing
- zero: sharding the weights and optimiser state
- roofline: the bound that halved traffic moves
