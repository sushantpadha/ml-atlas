---
title: "GPU synchronisation"
part: 6
tier: standard
status: reviewed
map-parent: shared-memory
question: "When must threads wait before consuming a shared tile?"
essence: "A block barrier makes prior shared-memory writes visible before participating threads read them."
graph-edges:
  needs: [shared-memory]
  coveredBy: [gpu-tiled-matmul]
research:
  pack: false
  sources: [cuda-extensions, cuda-advanced, cudabest]
---

## Topics

- hazard: Dependencies in a shared tile
- barrier: Barrier placement in a tiled loop
- warp: Warp-level synchronisation
- everyone: Block-uniform barrier calls
- limits: Barrier scope and cost

## Old plan, to trim

Trace read-after-write hazards and barrier participation. Apply to tiled products.
