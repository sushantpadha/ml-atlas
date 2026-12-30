---
title: "Sampling strategies"
part: 3
tier: standard
status: reviewed
map-parent: decoding
question: "How can generation balance variety and likely outputs?"
essence: "Temperature and probability truncation change which tokens can be sampled and how strongly high scores dominate."
graph-edges:
  needs: [decoding, softmax]
  coveredBy: [decoding]
research:
  pack: false
  sources: [nucleus, topk, minp]
---

## Topics

- tail: Cumulative probability of tail draws
- shape: Temperature scaling
- cut: Truncation rules
- settle: Choosing and diagnosing sampling rules

## Old plan, to trim

Track probability mass after truncation. Temperature also changes training gradients.
