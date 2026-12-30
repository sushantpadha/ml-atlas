---
title: "Sequence to sequence models"
part: 2
tier: standard
status: planned
map-parent: lstm
question: "How can one network turn an input sequence into an output sequence?"
essence: "An encoder represents the input and a decoder generates output tokens conditioned on that representation."
graph-edges:
  needs: [rnn, lstm]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Trace the fixed encoder summary into generation. Bahdanau-attention relaxes that bottleneck.
