---
title: "Matmul tiled for GPUs"
part: 6
tier: standard
status: reviewed
map-parent: cache-tiled-matmul
question: "How does a block reuse matrix values across GPU threads?"
essence: "A block loads input tiles into shared memory and accumulates many output products."
graph-edges:
  needs: [naive-matmul, shared-memory, synchronisation, coalescing, profiling]
  sameIdea:
    - { to: arithmetic-intensity, why: "The tile width sets how often each loaded entry is used." }
research:
  pack: false
  sources: [cudabest, ampere, gpu]
---

## Topics

- waste: Repeated loads in a matrix product
- share: Input tiles and traffic
- barriers: Block synchronization and implementation

## Old plan, to trim

**Essence.** Multiplying matrices uses each input entry many times, and traffic is saved only if those uses happen while the entry is in fast memory. The geometry of the product limits how much $M$ words can do, so $n^3$ multiply-adds need about $2n^3/\sqrt M$ transfers. A square tile of the output, held in place, attains this.

**Question.** Tiling clearly helps, but how large should a tile be, and could another ordering do better?

**Main result.** Any order of the $n^3$ multiply-adds of the ordinary algorithm, on a machine with $M$ words of fast memory, reads at least $2n^3/\sqrt M-2M$ words (Smith et al., theorem 3.7, for $C\leftarrow C+AB$).
- *Proof.* Cut the run into segments of $R$ reads. A segment sees at most $M+R$ entries of $A$, $B$ and $C$. By Loomis-Whitney, $N_A,N_B,N_C$ entries allow at most $\sqrt{N_AN_BN_C}\le((M+R)/3)^{3/2}$ products. Count segments, then choose $R=2M$.
- *Attained* to leading order: hold a $b\times b$ tile of $C$ with $b\approx\sqrt M$, and stream one column of $A$ and one row of $B$ at a time.
- *Corollary.* If compute grows by $\alpha$ against bandwidth, balance needs $\alpha^2$ more memory (Kung).

**Sections.**
1. Introduction and history: blocked algorithms, Hong and Kung (1981), Irony et al. (2004), the sharp constant (2017).
2. Traffic of the naive product: up to $2n^3$ reads, so 550 GB for $n=4096$ in float32.
3. Loop order and blocking: a tile of side $b$ gives $2n^3/b$. Is that the best form?
4. The communication lower bound.
5. An optimal schedule: which matrix stays, and the $\sqrt3$ lost by holding three full tiles.
6. Balance and tile size: join the bound to the roofline.
7. The GPU kernel: blocks, shared memory, two barriers, sums in registers.
8. Several levels: when one SM's tile is too small, tile again for L2.
9. Tensor cores: faster arithmetic raises $\alpha$, so tiles must grow.
10. Evidence: NVIDIA's staged kernels, and Goto's algorithm against the bound.
11. Limits: Strassen, sparse inputs, small matrices.

**Appendix.** Loomis-Whitney proof, reduction to fused multiply-adds, pebble game, CUDA listing.

**Neighbours.** Covers `naive-matmul`, `cache-tiled-matmul`, `shared-memory`, `tensor-cores`. Add `cuda-kernel`, `cuda-blocks`, `synchronisation`. `triton` stays a satellite. `flashattention` reuses the segment argument. `ptq` owns formats.

**Sources.**
- `caqa-6e` pp. 139-141: blocking, with $2N^3/B+N^2$. Pp. 592-594: systolic arrays, the tensor core's relative.
- `hongkung` pp. 2-3, 6: pebble game and the $n^3/\sqrt M$ order.
- `smith-lb` pp. 3-8: proof and schedules. `ballard11` pp. 1-5: generalisation. `kung85` pp. 1-4: balance.
- `cudabest`: staged kernel timings. `ampere` pp. 15-24, 35-37.

**Open points.**
- With $p$ SMs, sum the bound over them, with $M$ per SM. We derived this. Loads may be served by L2, so it bounds traffic into SMs, not device memory.
- On an A100 in float16, balance against device memory needs $b\approx401$, or 315 KB, above the 192 KB of shared memory. Against L2 it needs about 87 (`ampere` p. 35: 5120 bytes per cycle).
- The bound excludes Strassen and recomputation. "Optimal" always needs "for the ordinary algorithm".
- Irony et al. was not opened. Their credit comes from `smith-lb` p. 5.
