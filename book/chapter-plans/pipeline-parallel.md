---
title: "Pipeline parallelism"
part: 6
tier: standard
status: reviewed
map-parent: collectives
question: "How can different GPUs hold different layer groups?"
essence: "Pipeline parallelism gives each GPU a contiguous group of layers and passes only activations between neighbouring groups, far less traffic than splitting each layer. With M equal microbatches through S equal stages and transfers neglected, each stage is busy a share M/(M+S-1) of a pass, so more microbatches cut idle time but make each one smaller."
graph-edges:
  needs: [block]
  coveredBy: [zero]
  sameIdea:
    - { to: accumulation, why: "Both cut a batch into parts and add their gradients before one optimiser step; a pipeline has several parts in flight on different stages." }
    - { to: checkpointing, why: "GPipe uses the stages as checkpoint segments: each keeps its input and recomputes the rest for the backward pass." }
  tradesOff:
    - { to: tensor-parallel, why: "A pipeline sends far less than splitting every layer, at the price of stages that stand idle while the pipeline fills and drains." }
research:
  pack: false
  sources: [gpipe, pipedream, megatron2, scaling-gpus, llama3]
---

## Topics

- line: Splitting by layers
- micro: Microbatches and the bubble (main result)
- memory: Memory and load balance
- mix: Comparison with tensor and data parallelism

## Left to other chapters

- accumulation: adding the gradients of small batches
- checkpointing: recomputing activations
- tensor-parallel: splitting within a layer
- data-parallel: copies of the model and their gradients
- zero: sharding the training state
