---
title: "Paged attention"
part: 7
tier: standard
status: reviewed
map-parent: continuous-batching
question: "How can a server allocate KV cache without large contiguous blocks?"
essence: "Store cache in fixed-size blocks and map logical token positions to physical blocks."
graph-edges:
  needs: [kv-cache, continuous-batching]
  sameIdea:
    - { to: memory, why: "Virtual memory for a GPU. A table maps places in the text to blocks that lie anywhere." }
  fixes:
    - { to: kv-cache, why: "Storing KV caches in non-contiguous fixed-size blocks removes fragmentation and enables prefix sharing across requests." }
research:
  pack: false
  sources: [vllm]
---

## Topics

- reserve: The memory cost of contiguous caches
- pages: Blocks and the block table
- share: Shared prefixes and copy on write
- preempt: When the pool is empty
- size: The block size
- evidence: Measured throughput, and what it does not show
- limits: What paging does not change

## Old plan, to trim

Map logical tokens to physical blocks and count waste. Leave scheduling separate.
