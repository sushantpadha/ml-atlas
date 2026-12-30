---
title: "Mixed precision"
part: 6
tier: full
status: reviewed
tour: true
map-parent: null
question: "How does reduced precision fit larger training runs on a small GPU?"
essence: "Lower precision reduces storage and often speeds matrix arithmetic while sensitive operations keep enough range and accuracy."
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
- vanish: Rounding small updates
- saves: Memory and time saved
- use: Choosing a format
- limits: Limits

## Old plan, to trim

Compare short floating formats during training. Formats derives the representable grid.
