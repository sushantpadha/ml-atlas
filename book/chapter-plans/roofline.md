---
title: "The roofline model"
part: 6
tier: full
status: reviewed
tour: true
map-parent: arithmetic-intensity
question: "When does moving bytes limit performance more than arithmetic?"
essence: "Attainable FLOPs per second cannot exceed the lower of peak compute and bandwidth times arithmetic intensity."
graph-edges:
  needs: [arithmetic-intensity]
  coveredBy: [profiling]
research:
  pack: true
  sources: [roofline-paper, brrr, scaling-roofline, ampere]
---

## Topics

- balance: Why operation counts do not predict time
- two: The roofline bound
- predict: A repeated-multiplication experiment
- use: Choosing the next optimisation
- limits: Several boundaries and other limits

## Old plan, to trim

**Essence.** A processor does arithmetic at one rate and moves data at another, so a program takes at least the longer of the two times. Which limit applies depends on one ratio of the program, operations per byte moved, compared with the same ratio of the machine. A GPU raises both rates by keeping thousands of threads waiting at once, which helps only programs with that much independent work.

**Question.** The student can count operations. Why does that count fail to predict run time, and what does?

**Main result.** Let a kernel do $W$ operations and move $D_i$ bytes across level $i$. With peak $P$ and bandwidths $\beta_i$, $T\ge\max(W/P,\max_i D_i/\beta_i)$. For one level, speed is at most $\min(P,\beta I)$ with $I=W/D$. If each resource can reach its peak alone, running them in turn takes the sum, so overlap gains at most a factor of 2 (with $k$ resources, $k$). Second result: by Little's law, sustaining $\beta$ at latency $\ell$ needs $\beta\ell$ bytes in flight. This is why GPUs hold many threads.

**Sections.**
1. Introduction and history: the memory wall, balance (Kung, Callahan), roofline (2008).
2. Throughput, latency and concurrency: Little's law gives the parallelism a fast memory requires.
3. SIMT execution: how a GPU supplies it. Warps, SMs, divergence, occupancy.
4. The memory hierarchy: capacity and bandwidth at each level, since the bound needs a named boundary.
5. Arithmetic intensity: counting $W$ and $D$, first for an elementwise kernel.
6. The roofline bound: main result, with the ridge point $P/\beta$.
7. Ceilings below the roof: too few warps, uncoalesced access, missing matrix units. Each lowers one named rate.
8. Several levels and several peaks: vector against matrix units, L2 against device memory.
9. Prediction and measurement: He's repeated multiplication on an A100, then profiling.
10. Limits: a bound, not a forecast. Intensity depends on the algorithm and the cache, which leads to `gpu-tiled-matmul`.

**Appendix.** Coalescing counts, occupancy arithmetic, energy per operation and access.

**Neighbours.** Covers `throughput`, `memory`, `bandwidth`, `arithmetic-intensity`, `simt`, `coalescing`. Add `cpu-gpu`, `warps`, `occupancy` and `profiling`, which have no anchor. `gpu-tiled-matmul` owns minimal traffic, `kv-cache` the decode ceiling, and `zero` links between GPUs.

**Sources.**
- `caqa-6e` pp. 339-342: roofline. Pp. 343-361: SIMT and GPU memory. Pp. 380-382: a CPU against a GPU. P. 877: Little's law. P. 61: energy.
- `roofline-paper` pp. 3-5: model and ceilings. Pp. 9-10: fallacies.
- `kung85` pp. 2-3: balance, the theory source.
- `ampere` pp. 15-16, 35-37: rates and sizes. `volta-latency`: latencies. `brrr`: the experiment. `cudabest`: coalescing.
- Second textbook: none on hand.

**Open points.**
- H&P call SIMD threads what NVIDIA calls warps. Give one mapping table, then use NVIDIA's terms.
- Williams et al. say "operational intensity", for traffic between cache and DRAM. H&P say "arithmetic intensity". State ours.
- The factor of 2 assumes that peaks are attainable and that no launch or latency cost exists. A slow kernel does not refute the bound.
- A100 needs 622 KB in flight at an assumed 400 ns. Find a measured A100 latency.
- Section 3 carries nearly all the new hardware vocabulary. If it exceeds a quarter of the chapter, move divergence out.
