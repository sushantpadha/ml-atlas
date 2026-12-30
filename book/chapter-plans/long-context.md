---
title: "Long context"
part: 7
tier: standard
status: reviewed
map-parent: kv-cache
question: "What makes a very long prompt costly even with a KV cache?"
essence: "Prefill attention and stored KV state grow with context length, while usable recall requires separate evaluation."
graph-edges:
  needs: [kv-cache, positions, memory]
  sameIdea:
    - { to: hybrids, why: "Both ask how much memory a very long prompt needs." }
    - { to: rope, why: "Longer texts need new rotation angles. Squeezing the positions keeps the angles in the range seen in training." }
research:
  pack: false
  sources: [interpolation, lostmiddle, ruler, deepseekv4, vllm]
---

## Topics

- cost: Memory and arithmetic
- reduce: Which term a method reduces
- positions: Positions beyond the training length
- recall: Using what was read
- use: Long context or retrieval

## Old plan, to trim

Separate storage, positional reach and usable recall. RoPE addresses only position.
