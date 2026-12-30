---
title: "Bahdanau attention"
part: 2
tier: standard
status: planned
map-parent: seq2seq
question: "Why should a decoder revisit different source positions for each output token?"
essence: "Bahdanau attention keeps an encoder state for every source position and, before each output token, scores each one against the decoder state with a small network. The softmax of the scores weights the encoder states into a context vector for that step."
graph-edges:
  needs: [seq2seq, softmax]
  coveredBy: [attention]
research:
  pack: false
  sources: [d2l, bahdanau]
---

## Topics

- introduction: The fixed vector and the alignment of words
- annotations: Bidirectional encoder states
- context: The additive score and the context vector (main result)
- decoder: The decoder update with a new context at each step
- limits: Serial recurrences in the encoder and decoder

## Left to other chapters

- attention: softmax weights, the sentence-length experiment, the cost of additive scores and what the weights mean
- seq2seq: the encoder, the decoder and the fixed-size state
- softmax: the softmax map
