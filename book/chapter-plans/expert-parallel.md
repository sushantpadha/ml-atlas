---
title: "Expert parallelism"
part: 6
tier: standard
status: published
map-parent: collectives
question: "How can a mixture of experts place different experts on different GPUs?"
essence: "Expert parallelism gives each of Z GPUs whole experts of a mixture and moves each token's row to its experts and back, so traffic grows with the routed tokens and not with the expert weights. With even routing and 16-bit rows, expert arithmetic takes longer than these exchanges when the hidden width of a two-matrix expert exceeds about (C/W)(Z-1)/Z, for compute rate C and link bandwidth W; uneven routing leaves GPUs idle."
graph-edges:
  needs: [collectives, moe, data-parallel]
  sameIdea:
    - { to: tensor-parallel, why: "Both pay only with a wide hidden layer, but tensor parallelism moves partial sums for every token, while experts receive only the rows routed to them." }
research:
  pack: false
  sources: [scaling-gpus, sparsemoe, gshard, switch, deepseekv3]
---

## Topics

- idle: Why replicating every expert is expensive
- mail: The all-to-all exchange (main result)
- uneven: Load balance
- compare: Comparison with data and tensor parallelism

## Left to other chapters

- moe: the router and how balancing changes learning
- data-parallel: replicating the model and its token threshold
- tensor-parallel: splitting the matrices of one expert
- collectives: the all-to-all
- interconnects: link rates inside and between servers
