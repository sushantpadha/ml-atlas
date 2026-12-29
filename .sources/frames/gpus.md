### roofline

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

### gpu-tiled-matmul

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

### flashattention

**Essence.** Attention has small inputs and a small output but a quadratic intermediate, and the intermediate need never leave the chip. Softmax seems to forbid this, because each weight needs its whole row. A running maximum and sum per query remove the obstacle exactly, so traffic falls while arithmetic stays quadratic.

**Question.** Can exact attention run without storing its $N\times N$ matrix, and how little data can it move?

**Main result.** For one head of width $d$ and $M$ words of fast memory.
- *Exactness.* After any set of keys, keep $m=\max_j s_j$, $\ell=\sum_j e^{s_j-m}$ and $u=\sum_j e^{s_j-m}v_j$. Two such states merge by rescaling to the larger maximum. The merge is associative, so $u/\ell$ is the softmax output for every tiling (induction).
- *Traffic.* Holding $b$ queries and their outputs while all keys and values stream past reads about $2N^2d/b$ words. With $b\approx M/2d$ this is $\Theta(N^2d^2/M)$.
- *Optimality.* For $M\ge d^2$, no schedule using ordinary matrix products does better by more than a constant (Saha and Ye). A segment with $O(M)$ words sees $O(M/d)$ whole rows, so it completes $O(M^2/d^2)$ scores. Partial scores add only $O(M)$.

**Sections.**
1. Introduction and history: approximate attention cut arithmetic but often not time.
2. Traffic of materialised attention: about $4N^2$ words forward.
3. Tiling two chained products: possible at once without softmax.
4. Online softmax: the first result removes the obstacle.
5. The algorithm and its traffic: second result.
6. The lower bound: third result. Attention beats the matrix-product bound $N^2d/\sqrt M$ by $\sqrt M/d$, because the scores are never output.
7. The backward pass: rebuild scores from $m$ and $\ell$. More arithmetic, less time.
8. Measured gains.
9. After traffic: versions 2 and 3 attack non-matrix work, warp partition and idle units. The bottleneck moved, as the roofline predicts.
10. Limits: quadratic arithmetic, short sequences, no returned weights.

**Appendix.** Backward derivation, block-sparse variant, fast-multiplication bound, FlashAttention-4.

**Neighbours.** Covers `attention-io`, `attention-matrix`, `attention-tiling`, `softmax-tiling-problem`, `online-softmax`, `flashattention-backward`, `-2`, `-3`, `-later`. `linear-attention` changes the function. `checkpointing` owns recomputation. A0 is multi-head attention, so stay with one head and give no module, head reshaping or mask plumbing.

**Sources.**
- No textbook on hand covers it. `caqa-6e` pp. 139-141 gives blocking.
- `flash` pp. 5-6, 23-24: algorithm, theorem 2, figure 2. `online` pp. 3-4: the merge.
- `attention-io-lb` pp. 3, 8-10: optimality.
- `flash2` pp. 1-5, `flash3` pp. 1-6 and 9: later bottlenecks. `flash4`.

**Open points.**
- The original's proposition 3 only excludes improvement for *all* $M$ at once, from the size of the input and output. Credit optimality to Saha and Ye.
- Theorem 2 gives materialised attention $\Theta(Nd+N^2)$ for all $M\ge d$. For $M<d^2$ this conflicts with the matrix-product bound. State $M\ge d^2$.
- Figure 2's 66.6 GFLOPs is below one dense $QK^\top$ for the stated batch (137). Quote traffic and time, and flag the count.
- "Exact" means in real arithmetic.
- Our loop holds queries, as in version 2. Algorithm 1 holds keys. Traffic has the same order.

### zero

**Essence.** A training step can be split across GPUs by examples, by the width of each layer or by depth, and each cut sends a different tensor. Splitting by examples sends the least when batches are large but copies the whole training state. ZeRO removes the copies by giving each parameter's update one owner, and its first two stages add no traffic.

**Question.** A model's training state does not fit on one GPU. What should be divided, and what does each choice cost?

**Main result.** Let $N$ GPUs train $\Psi$ parameters.
- *All-reduce.* Without compression, some GPU must communicate at least $2\frac{N-1}N\Psi$ numbers. For each number, $N-1$ messages are needed to form the sum and $N-1$ more to spread it. A ring attains this as a reduce-scatter followed by an all-gather.
- *ZeRO.* If the update acts on each coordinate separately, it can run between the halves on $\Psi/N$ coordinates per GPU. The iterates are unchanged, traffic stays $2\Psi$, and state falls from $16\Psi$ bytes to $2\Psi+14\Psi/N$. Sharding the parameters too gives $16\Psi/N$ for $3\Psi$ traffic.

**Sections.**
1. Introduction and history: data parallel SGD, model parallelism, ZeRO (2019).
2. Memory of a training step: the 16 bytes, and activations separately.
3. Links and the cost model: time $a+V/\beta$ per message.
4. Collectives and the all-reduce bound: first result.
5. Data parallelism: identical iterates, and the tokens needed per GPU.
6. Sharding the state: second result, in three stages.
7. Tensor parallelism: cut the width when one layer or batch is too large.
8. Pipeline parallelism: cut the depth. Idle share $(K-1)/(M+K-1)$ for $K$ stages and $M$ microbatches.
9. Choosing the cut: one table of operations per byte sent.
10. Evidence: ZeRO's memory table, FSDP, Megatron's combinations.
11. Limits: latency, stragglers, failures, activations.

**Appendix.** Ring trace, tree algorithms, FSDP prefetching, interleaved schedules, activation partitioning.

**Neighbours.** Covers `collectives`, `data-parallel`, `tensor-parallel`, `pipeline-parallel`, `fsdp`. Add `interconnects`. Title it "Distributed training and ZeRO", keeping the id. `moe` owns `expert-parallel`, `sgd` batch size, `checkpointing` activations, `ptq` precision.

**Sources.**
- `caqa-6e` pp. 987-988: bisection bandwidth. P. 649: all-reduce exercise. No book on hand covers ZeRO.
- `ring` pp. 4-10: bound and algorithm.
- `zero-paper` pp. 7-14: state, stages, traffic.
- `megatron` pp. 4-5, `gpipe` pp. 4-5, `megatron2` pp. 2-4: the other cuts.
- `fsdp-paper` pp. 3-10: practice. `scaling-gpus`: parallelism rooflines.

**Open points.**
- Table in section 9, derived by us for float16, an MLP width of $4d$, $T$ tokens per GPU (data) and full overlap: data $1.5T$, tensor $4.5d/N$, pipeline $18dL/N$ operations per byte sent. H100 balance on NVLink is about 2,200, so width 4,096 supports about 8 GPUs. Check against `scaling-gpus`.
- The old chapter needs 2,200 tokens, since it overlaps only the backward pass. Full overlap gives 1,466. Choose one.
- The bound covers all-reduce, not training. We found no proof that $3\Psi$ is minimal for stage 3.
- "Unchanged" fails for optimisers that couple coordinates, and for rounding.
- Ring counts leave out latency, which grows with $N$.

### training-compute

**Essence.** Training compute counts the operations of a training run, which makes runs on different hardware comparable. The count is usually an estimate, from the model or from the hardware. Its growth splits into spending, hardware and duration, while better algorithms change how much the same count achieves.

**Question.** How can the size of an unpublished training run be estimated, and what share of progress does compute explain?

**Main result.**
- *Two estimators.* $C=6P_{\text{active}}D$ from the model, and $C=ntFu$ from $n$ chips, time $t$, peak $F$ and utilisation $u$. Knowing both determines $u$. In logarithms, errors and growth rates add.
- *When algorithmic progress is one number.* Let $C_i(\ell)$ be the compute that method $i$ needs for loss $\ell$, with strictly decreasing loss curves. The saving $C_0(\ell)/C_1(\ell)$ equals a constant $A$ at every $\ell$ exactly when $L_1(C)=L_0(AC)$, a pure shift in $\log C$. For $L_i=E+k_iC^{-\gamma_i}$ the saving varies as $(\ell-E)^{1/\gamma_1-1/\gamma_0}$, so different exponents make it depend on scale. Proof: invert the curves.

**Sections.**
1. Introduction and history: Amodei and Hernandez (2018), then Sevilla et al. (2022).
2. Definition and scope: final run, operation type, precision, omissions.
3. Estimation from the model: uses `chinchilla`'s count, corrected for sparse and convolutional layers.
4. Estimation from the hardware: utilisation, bounded by the roofline.
5. Agreement: GPT-3, and Llama 3.1 405B with $u\approx0.35$.
6. Growth over time: log-linear regression, and why threefold errors barely move a slope over a decade.
7. Decomposing growth: spending, operations per dollar, duration, utilisation.
8. Power and energy: $E=\bar p\,t\cdot\mathrm{PUE}$, the physical constraint on the same product.
9. Algorithmic progress: second result, then the measurements.
10. Compute and capability: milestones, and why a correlation of dated systems is not a causal effect.
11. Limits: post-training, synthetic data, disclosure.

**Appendix.** AlexNet by layer, regression standard error, cost model, carbon.

**Neighbours.** Covers `algorithmic-progress`, `compute-milestones`, `flops-dollar`, `power`. `chinchilla` owns $6PD$ and allocation, `emergence` thresholds, `test-time-compute` inference.

**Sources.**
- `caqa-6e` pp. 36-37, 90: the end of Dennard scaling. Pp. 515-516: PUE. P. 61: energy per operation. No second textbook.
- `computetrends` pp. 1-6, 16, 24: original dataset, regressions and weaknesses.
- `patterson` pp. 5-6, 18: GPT-3 inputs. `llama3`, `llamacard`.
- `trainingcost` pp. 1-5: cost grows 2.4 times a year (90% interval 2.0 to 2.9).
- `algoprogress` pp. 1-8: compute for fixed performance halves about every 8 months (95% interval 5 to 14).
- `gundlach25` pp. 1-5: tests that figure and finds scale dependence. `epochgrowth`, `epochtrends`: current rates.

**Open points.**
- The two GPT-3 estimates are not independent if OpenAI's 24.6 TFLOP/s was computed from the operation count. Find out. Patterson et al. p. 18 only reports it.
- Regression averages out independent errors, but not a shared bias in $u$ or selection of record runs.
- Halving in 8 months assumes the pure shift. `algoprogress` p. 8 already warns of scale dependence.
- Dividing Epoch's compute growth by cost growth mixes different samples. Treat it as a check only.
- The equivalence is elementary. We did not search for its first statement.
- Dated rates expire, so give the date in the text.
