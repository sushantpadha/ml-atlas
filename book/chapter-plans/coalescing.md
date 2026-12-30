---
title: "Coalesced access"
part: 6
tier: standard
status: reviewed
map-parent: cuda-blocks
question: "Why does the address pattern of neighboring threads matter?"
essence: "A warp load requests every aligned 32-byte segment that its lanes touch. Reading 4-byte words at a stride of s words from an aligned start, a full warp uses a share 1/s of the requested bytes up to s = 8 and one eighth beyond, although caches can make device traffic smaller."
graph-edges:
  needs: [cuda-blocks, memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cudabest, ampere]
---

## Topics

- segment: Global memory segments
- count: Counting segments from addresses (main result)
- caches: Cache reuse and shared memory

## Left to other chapters

- cuda-blocks: how block coordinates become warps
- shared-memory: bank conflicts in shared memory
- naive-matmul: segment counts for a threadwise matrix product
- gpu-tiled-matmul: loading tiles in a block
- memory: the memory levels and caches
