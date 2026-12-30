---
title: "Continuous batching"
part: 7
tier: standard
status: published
map-parent: prefill-decode
question: "How can a server keep GPUs busy as requests finish at different times?"
essence: "Continuous batching chooses the requests in the batch anew before every decoding step, so a finished answer leaves at once and a waiting request takes its place. If all requests are present from the start, every step takes the same time and prompts and memory cost nothing, it finishes them all within twice the shortest possible time."
graph-edges:
  needs: [prefill-decode]
  sameIdea:
    - { to: simt, why: "A fixed batch runs until its longest answer ends, as a warp repeats a loop until its longest lane is done. In both, members that finish early leave their places idle." }
research:
  pack: false
  sources: [orca, sarathi, splitwise, vllm, graham69]
---

## Topics

- bus: Batching whole requests
- step: Scheduling at every iteration
- bound: How good is the schedule? (main result)
- memory: Admission and memory
- stall: Prefill stalls and chunked prefill
- evidence: Measured gains and their limits

## Left to other chapters

- prefill-decode: the time that one prompt pass or one decoding step takes
- kv-cache: why each running request holds a cache and how large it is
- paged-attention: allocating the caches of the batch in blocks
