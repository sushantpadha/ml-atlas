---
title: "LSTMs"
part: 2
tier: standard
status: planned
map-parent: rnn
question: "How can a recurrent model preserve information across many time steps?"
essence: "An LSTM uses gates and a cell state to control writing, keeping and reading information."
graph-edges:
  needs: [rnn, backprop]
  fixes:
    - { to: rnn, why: "Gated additive cell states mitigate the vanishing gradients that stop vanilla RNNs from carrying long-range memory." }
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Follow cell retention and updates. Seq2seq uses states across two networks.
