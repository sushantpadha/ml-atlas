---
title: "Sampling strategies"
part: 3
tier: standard
status: reviewed
map-parent: decoding
question: "How can generation balance variety and likely outputs?"
essence: "When tokens are drawn at random, temperature sharpens or flattens the next-token probabilities without changing their order, and truncation removes unlikely tokens before the draw. Truncation matters because unlikely tokens can together hold enough probability that one is almost surely drawn somewhere in a long text."
graph-edges:
  needs: [decoding, softmax]
  coveredBy: [decoding]
research:
  pack: false
  sources: [nucleus, topk, minp]
---

## Topics

- tail: Cumulative probability of tail draws
- shape: Temperature scaling (main result)
- cut: Truncation rules
- settle: Choosing and diagnosing sampling rules

## Left to other chapters

- decoding: greedy and beam search, and choosing by expected utility
- gpt: exact sampling from the model one token at a time
- softmax: the softmax map and temperature as a comparison among classes
- temperature: the gradient under a temperature, and choosing or learning it
