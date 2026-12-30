---
title: "Prefill and decode"
part: 7
tier: standard
status: published
map-parent: kv-cache
question: "Why do prompt processing and token generation stress hardware differently?"
essence: "Prefill passes all prompt tokens through the model at once, and decode passes one new token per request. A decode pass rereads the weights and cache to do little arithmetic, so at rated chip speeds a long prompt is limited by arithmetic and a small decode batch by memory bandwidth."
graph-edges:
  needs: [kv-cache]
  coveredBy: [kv-cache]
  sameIdea:
    - { to: roofline, why: "Prefill sits under the flat compute limit and decode under the slanted memory limit." }
research:
  pack: false
  sources: [palminference, splitwise, h100]
---

## Topics

- two: The two phases of generation
- limits: Arithmetic time and memory time (main result)
- share: Consequences for serving

## Left to other chapters

- kv-cache: what is stored for reuse and the bound on decoding throughput
- roofline: the bound from arithmetic and memory rates, for any kernel
- continuous-batching: keeping the batch full as answers end at different times
- paged-attention: where the caches of a batch are stored
- speculative-decoding: checking several drafted tokens in one pass
