---
title: "Paged attention"
part: 7
tier: standard
status: reviewed
map-parent: continuous-batching
question: "How can a server allocate KV cache without large contiguous blocks?"
essence: "Paged attention stores each key and value cache in small blocks of equal size, taken as the text grows and found through a table, so a sequence wastes less than one block and equal prefixes can share blocks. The attention result is the same in exact arithmetic, and one long sequence still needs just as much cache."
graph-edges:
  needs: [kv-cache, continuous-batching]
  sameIdea:
    - { to: memory, why: "Virtual memory for a GPU. A table maps places in the text to blocks that lie anywhere." }
  fixes:
    - { to: kv-cache, why: "A cache stored as one array per request reserves room for its longest text. Small blocks taken on demand leave fewer than one block unused per sequence and let equal prefixes be shared." }
research:
  pack: false
  sources: [vllm]
---

## Topics

- reserve: The memory cost of contiguous caches
- pages: Blocks and the block table (main result)
- share: Shared prefixes and copy on write
- preempt: When the pool is empty
- size: The block size
- evidence: Measured throughput, and what it does not show
- limits: What paging does not change

## Left to other chapters

- kv-cache: what is cached and why an unchanged prefix can be reused
- continuous-batching: choosing which requests run at each step
- online-softmax: computing a softmax from scores that arrive in blocks
- gqa: fewer numbers cached per token by sharing heads
- mla: fewer numbers cached per token by a shared latent
- sliding-window: bounding the cache by attending to recent tokens only
- long-context: the cost of one very long sequence
