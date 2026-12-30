---
title: "Long context"
part: 7
tier: standard
status: published
map-parent: kv-cache
question: "What makes a very long prompt costly even with a KV cache?"
essence: "With full attention, the cache of a prompt grows in proportion to its length and the arithmetic of reading it with the square of the length. A model that accepts a long prompt may still fail far beyond its training length or miss facts inside it, so the window size alone promises neither."
graph-edges:
  needs: [kv-cache, positions]
  sameIdea:
    - { to: hybrids, why: "Both ask how much memory a very long prompt needs." }
    - { to: rope, why: "Longer texts need new rotation angles. Squeezing the positions keeps the angles in the range seen in training." }
research:
  pack: false
  sources: [interpolation, lostmiddle, ruler, deepseekv4, vllm]
---

## Topics

- cost: Memory and arithmetic (main result)
- reduce: Which term a method reduces
- positions: Positions beyond the training length
- recall: Using what was read
- use: Long context or retrieval

## Left to other chapters

- kv-cache: exact reuse of keys and values, and the bound on decoding speed
- rope: rotary position embeddings and why scores depend on the offset
- gqa: sharing key and value heads among groups of query heads
- mla: the latent cache
- sliding-window: the causal window and its reach
- sparse-attention: long links added to a window
- flashattention: computing full attention without storing the scores
- rag: selecting passages and testing whether they support the answer
