---
title: "Pipeline parallelism"
part: 6
tier: standard
status: reviewed
map-parent: collectives
question: "How can different GPUs hold different layer groups?"
essence: "Pass microbatches through layer stages while scheduling stages to reduce idle time."
graph-edges:
  needs: [collectives, block]
  coveredBy: [zero]
  sameIdea:
    - { to: checkpointing, why: "Each stage keeps its input and recomputes the inside for the backward pass." }
research:
  pack: false
  sources: [gpipe, pipedream, megatron2, scaling-gpus, llama3]
---

## Topics

- line: Splitting by layers
- micro: Microbatches and the bubble
- memory: Memory and load balance
- mix: Comparison with tensor and data parallelism

## Old plan, to trim

Count idle slots under a microbatch schedule. Distinguish scheduling from accumulation.
