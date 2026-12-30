---
title: "KV cache"
part: 7
tier: standard
status: published
map-parent: null
question: "Why avoid recomputing past keys and values during generation?"
essence: "In a causal model a new token leaves the keys and values of earlier tokens unchanged, so generation can store them and compute only the new row, as long as old positions keep their numbers. The store grows with every token and is read at every step, so this memory traffic, more than arithmetic, often limits decoding speed."
graph-edges:
  needs: [attention, masks]
  sameIdea:
    - { to: mqa, why: "Fewer key and value heads mean fewer numbers stored per token." }
    - { to: state-space-models, why: "Both carry the past forward. A cache grows with every token and a state keeps its size." }
  makesPractical:
    - { to: decoding, why: "Caching past keys and values lets each decoding step compute one attention row per head in place of the whole causal triangle." }
research:
  pack: false
  sources: [palminference, vllm, mistral, mqa, orca, h100]
---

## Topics

- again: The cost of recomputing the prefix
- past: Causal invariance and exact reuse (main result)
- bill: Size and validity of the cache
- bandwidth: The bandwidth bound on decoding
- alternatives: Ways to make the cache smaller

## Left to other chapters

- gpt: the proof that the whole network is causal
- prefill-decode: the arithmetic and memory time of prompt processing and of generation
- mqa: one key head and one value head shared by all query heads
- gqa: key and value heads shared by groups, and checkpoint conversion
- mla: caching one short latent vector per token
- sliding-window: the rolling cache and how far a stack of windows reaches
- linear-attention: attention whose stored state has a fixed size
- paged-attention: allocating the cache in blocks and sharing prefixes
