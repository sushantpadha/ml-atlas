---
title: "LSTMs"
part: 2
tier: standard
status: planned
map-parent: rnn
question: "How can a recurrent model preserve information across many time steps?"
essence: "An LSTM keeps a cell state that it changes by addition, with learned gates that decide what to write, keep and read. Along this direct path the gradient is scaled at each step only by the gate that keeps the state, so it can survive many steps while that gate stays near one."
graph-edges:
  needs: [rnn, backprop]
  sameIdea:
    - { to: residual, why: "Both add a change to a value that is carried forward, which gives the gradient an additive path. An LSTM gates what it carries, and a residual block carries all of it." }
  fixes:
    - { to: rnn, why: "A plain recurrent network multiplies the gradient by the same weight matrix at every step. An LSTM adds to a cell state under gates, and along that path the gradient is scaled only by the gate that keeps the state." }
research:
  pack: false
  sources: [d2l]
---

## Topics

- introduction: The short memory of plain recurrent networks
- cell: The cell state and its gates
- gradient: The gradient along the cell state (main result)
- variants: The forget gate and other variants
- evidence: Measured tasks with long delays
- limits: Cost and serial computation

## Left to other chapters

- rnn: the plain recurrence and its vanishing gradients
- residual: an additive path through depth without gates
- swiglu: a gate inside a feed-forward layer
- seq2seq: LSTMs that translate sequences
