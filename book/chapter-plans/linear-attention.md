---
title: "Linear attention"
part: 3
tier: standard
status: published
map-parent: attention
question: "Can attention avoid comparing every pair of tokens, and what must it give up?"
essence: "If the weight of a key is a dot product of a fixed number of nonnegative features of query and key, keys and values can be summed once before any query arrives, so cost grows linearly with length and causal decoding keeps a state of fixed size. This is a different kernel from softmax attention, and a fixed state cannot keep arbitrarily many tokens apart."
graph-edges:
  needs: [attention]
  sameIdea:
    - { to: kernel-approximation, why: "Both replace a kernel by a finite dot product of features so that a sum is computed once." }
    - { to: kernel-regression, why: "Both average values by kernel weights. A kernel with a short list of features lets the sums be prepared before the query arrives." }
    - { to: kernels, why: "Both use a kernel written as a dot product of features. Here the features are few, so the keys can be summed first." }
    - { to: rnn, why: "Like an RNN, the causal form carries a fixed state from token to token." }
  tradesOff:
    - { to: attention, why: "Cost grows linearly with length, but C features can keep at most C keys apart, a limit softmax does not have." }
research:
  pack: false
  sources: [linear]
---

## Topics

- order: Factorising the similarity
- hand: Two orders of summation (main result)
- price: What a finite feature map gives up
- evidence: Measured speed and quality

## Left to other chapters

- attention: softmax attention and its kernel form
- kernel-approximation: approximating a kernel by random features
- state-space-models: linear state updates and the limit of a finite state
- hybrids: mixing exact attention layers with fixed-state layers
- flashattention: computing exact attention without storing the score matrix
- sparse-attention: cutting the cost by scoring fewer pairs
