---
title: "Attention reads and writes"
part: 6
tier: standard
status: reviewed
map-parent: null
question: "What data movement does ordinary attention perform?"
essence: "Materialising scores and probabilities writes and rereads N by N values for each head."
graph-edges:
  needs: [attention, memory]
  sameIdea:
    - { to: arithmetic-intensity, why: "A huge intermediate result pins the ratio at half the head width." }
research:
  pack: false
  sources: [flash, roofline-paper, ampere]
---

## Topics

- ledger: Memory traffic for one attention head
- limit: Operational intensity and the Roofline bound
- flops: Measured traffic and runtime

## Old plan, to trim

Count intermediate reads and writes per kernel. Attention-matrix isolates the largest object.
