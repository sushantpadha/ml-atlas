---
title: "The GPU memory hierarchy"
part: 6
tier: full
status: reviewed
tour: true
map-parent: warps
question: "Why can the same computation be fast or slow depending on data placement?"
essence: "A GPU's memories grow larger and slower with distance from the arithmetic units. When data do not fit close by and each word is used p times, reordering the work so that all p uses happen while the word stays close cuts the words fetched by a factor of p."
graph-edges:
  needs: [warps]
  coveredBy: [profiling]
research:
  pack: false
  sources: [ampere, volta-latency, cudabest, gpu, cuda-capabilities]
---

## Topics

- budget: Capacity per thread
- distance: Latency and traffic
- reuse: Reuse by reordering (main result)
- check: Caches and shared memory

## Left to other chapters

- bandwidth: the bytes per second of each link
- occupancy: hiding latency with resident warps
- coalescing: which addresses share one memory transaction
- shared-memory: staging data in shared memory
- arithmetic-intensity: operations per byte
- gpu-tiled-matmul: tiling a matrix product on a GPU
- flashattention: tiling attention in spite of the softmax
