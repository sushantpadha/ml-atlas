---
title: "Matmul tiled for caches"
part: 6
tier: standard
status: reviewed
map-parent: naive-matmul
question: "How does blocking reduce matrix traffic on a CPU?"
essence: "Compute a block of outputs while its input blocks remain in cache."
graph-edges:
  needs: [naive-matmul, memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [smith-lb, goto]
---

## Topics

- lines: Cache-line traffic in the triple loop
- tiles: Blocking all three loops
- which: Keeping one input tile resident
- limits: Associativity, pages and further levels

## Old plan, to trim

Size working sets for cache locality. GPU tiling adds explicit cooperation.
