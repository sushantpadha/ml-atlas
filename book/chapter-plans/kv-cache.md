---
title: "KV cache"
part: 7
tier: standard
status: reviewed
map-parent: null
question: "Why avoid recomputing past keys and values during generation?"
essence: "Store past keys and values and append new ones so decoding attends to the history without rebuilding it."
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
- past: Causal invariance and exact reuse
- bill: Size and validity of the cache
- bandwidth: The bandwidth bound on decoding
- alternatives: Ways to make the cache smaller

## Old plan, to trim

**Essence.** In a causal model, new tokens never change the internal states of old ones, so past keys and values can be stored and reused exactly. This turns generation from an arithmetic problem into a memory problem, and the size of the cache per sequence then governs both batch size and speed.

**Question.** Why is generating a token slow on hardware that processes a prompt quickly, and which changes to attention help?

**Main result.**
- *Exact reuse.* If every operation at position $t$ depends only on positions $\le t$, and weights and position assignments are fixed, appending a token leaves all earlier keys and values unchanged. Induction over layers. Total attention scores for $T$ tokens fall from order $T^3$ to order $T^2$.
- *Bandwidth ceiling.* Let a decode step read $W$ bytes of weights and $C$ bytes of cache for each of $b$ sequences, at bandwidth $\beta$. Then throughput is at most $b\beta/(W+bC)<\beta/C$. Batching shares the weights but never the cache. Memory $M$ also requires $b\le(M-W)/C$. So once batches are large, only a smaller $C$ helps.

**Sections.**
1. Introduction and history: incremental decoding, Shazeer (2019).
2. Causal invariance and exact reuse: first result.
3. Cache size: $2Lh_{kv}d_h$ numbers per token, worked for a 7B model.
4. Prefill and decode: the same network with different ratios of arithmetic to memory traffic.
5. The bandwidth ceiling: second result, which sets the target for the rest.
6. Sharing keys and values: MQA, then GQA as the interpolation.
7. Low-rank caches: MLA, why absorbing the up-projections avoids rebuilding keys, and why RoPE needs a separate path.
8. Bounding the length: rolling windows and attention sinks.
9. Comparison table: bytes per token, quality, conversion cost.
10. Limits: quantised caches, eviction, quality evidence. Fixed-size state links to `linear-attention`.

**Appendix.** Shazeer's operation counts, checkpoint conversion, MLA in full.

**Neighbours.** Covers `mqa`, `gqa`, `mla`, `prefill-decode` and only the rolling cache of `sliding-window`. `linear-attention` owns how far windows reach. `roofline` owns the performance model. `paged-attention`, `continuous-batching` and `speculative-decoding` own serving. `gpt` proves causality, which is restated here.

**Sources.**
- Hennessy and Patterson, PDF pp. 339-342, sec. 4.3: roofline. No book covers the cache, and Murphy omits it.
- `mqa` pp. 3-6, secs. 2.3-3.1: memory-to-arithmetic ratios $n/d$ and $n/(dh)$. P. 8, table 1: BLEU 26.7 to 26.5.
- `gqa` pp. 1-4. `deepseekv2` pp. 7-9, sec. 2.1. `mistral` pp. 2-3.
- `palminference` pp. 2-3, sec. 2: measured trade-offs and a 3 TB cache example.
- `attn-sinks` pp. 2-6: a plain window fails, sinks repair it.

**Open points.**
- The throughput formula is simple and probably published, perhaps in the JAX scaling book. Find it. It ignores overlap, on-chip caches and communication, and is an upper bound.
- "Exact" means exact in real arithmetic. Batched kernels can change the last bits.
- Bidirectional attention, batch statistics and re-indexed positions all break reuse.
- MLA's table uses $d_c=4d_h$. Its quality comparison is by its authors.
- The graph puts MQA, GQA and MLA in Part 3 but this chapter in Part 7. Move it forward, or make those pages link ahead.
