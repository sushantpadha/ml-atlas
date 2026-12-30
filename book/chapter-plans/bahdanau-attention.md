---
title: "Bahdanau attention"
part: 2
tier: standard
status: planned
map-parent: seq2seq
question: "Why should a decoder revisit different source positions for each output token?"
essence: "The decoder scores encoder states and uses their softmax-weighted sum as a step-specific context."
graph-edges:
  needs: [seq2seq, softmax]
  coveredBy: [attention]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Align decoder steps with encoder states. Attention generalises the scoring rule.
