---
title: "RNNs"
part: 2
tier: standard
status: planned
map-parent: word2vec
question: "How can a model process a sequence one item at a time?"
essence: "An RNN updates a shared hidden state using the current input and previous state."
graph-edges:
  needs: [mlp, backprop]
research:
  pack: false
  sources: [d2l]
---

## Old plan, to trim

Unroll recurrent state and repeated derivatives. LSTM adds gated memory.
