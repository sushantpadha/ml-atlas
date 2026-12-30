---
title: "Expert parallelism"
part: 6
tier: standard
status: reviewed
map-parent: collectives
question: "How can a mixture of experts place different experts on different GPUs?"
essence: "Route tokens to the devices that hold their selected experts and return outputs."
graph-edges:
  needs: [collectives, moe]
  coveredBy: [moe, zero]
  sameIdea:
    - { to: tensor-parallel, why: "Both need a wide hidden layer to pay for each token's row on the link." }
research:
  pack: false
  sources: [scaling-gpus, sparsemoe, gshard, switch, deepseekv3]
---

## Topics

- idle: Why replicating every expert is expensive
- mail: The all-to-all exchange
- uneven: Load balance
- compare: Comparison with data and tensor parallelism

## Old plan, to trim

Dispatch and return routed tokens. MoE owns the selection rule.
