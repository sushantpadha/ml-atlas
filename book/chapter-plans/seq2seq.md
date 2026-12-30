---
title: "Sequence to sequence models"
part: 2
tier: standard
status: planned
map-parent: lstm
question: "How can one network turn an input sequence into an output sequence?"
essence: "A sequence to sequence model encodes the input into a state of fixed size, and a decoder produces the output one token at a time from that state and the tokens before. Input and output can then differ in length, but everything about the input must pass through the one state."
graph-edges:
  needs: [rnn, lstm]
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: Translation between sequences of different lengths
- model: The encoder state and the conditional decoder (main result)
- training: Training on the true previous token and generating from the model's own
- evidence: Deep LSTMs and reversed input order in translation
- limits: The single state as a bottleneck

## Left to other chapters

- lstm: the gated cells that encode and decode
- gpt: the product of next-token probabilities, and errors from a model's own prefixes
- decoding: searching over output sequences
- attention: the fixed-vector problem measured against sentence length
