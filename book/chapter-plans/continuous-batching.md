---
title: "Continuous batching"
part: 7
tier: standard
status: reviewed
map-parent: prefill-decode
question: "How can a server keep GPUs busy as requests finish at different times?"
essence: "Admit and remove sequences between decoding steps instead of waiting for a fixed batch to finish."
graph-edges:
  needs: [prefill-decode]
  sameIdea:
    - { to: warps, why: "A fixed batch waits for its longest member, as a warp waits for its slowest lane." }
research:
  pack: false
  sources: [orca, sarathi, splitwise, vllm, graham69]
---

## Topics

- bus: Batching whole requests
- step: Scheduling at every iteration
- bound: How good is the schedule?
- memory: Admission and memory
- stall: Prefill stalls and chunked prefill
- evidence: Measured gains and their limits

## Old plan, to trim

Admit new sequences between steps. Paged-attention manages their storage.
