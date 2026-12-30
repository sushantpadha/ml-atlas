# Source pack: `roofline`, with satellites `throughput`, `cpu-gpu`, `simt`, `warps`

Gathered 2026-12-29 for the TinyCLIP path. "Ours" marks a derivation, computation or example made for this pack; none is claimed as new, and the writer should check it. Numbers tagged [check] are recomputed by `book/packs/roofline-check.py` (standard library, no GPU). No benchmark was run. "PDF p." is the page of the PDF file.

## 0. Assignment and boundaries

`roofline` is already drafted, as are `memory`, `bandwidth`, `arithmetic-intensity`, `occupancy`, `coalescing` and `profiling`. This pack does not ask for changes to them. The four satellites are `planned` in `docs/PROGRESS.md`, in the order `throughput` → `cpu-gpu` → `simt` → `warps` → `memory`, and `src/graph.ts` marks each `full`.

| Chapter | Graph question | Owns | Links out for |
| --- | --- | --- | --- |
| `throughput` | Why can a GPU finish more training examples even if one job starts slower? | latency, throughput, concurrency, Little's law | resource ceilings → `roofline` |
| `cpu-gpu` | Why do CPUs and GPUs allocate silicon differently? | the two design goals, evidence on speedups, offload cost | execution model → `simt`; bandwidth → `bandwidth` |
| `simt` | How does one instruction run across many data elements? | thread → warp → lane, SIMD against SIMT, what divergence costs | masks over time, scheduling → `warps` |
| `warps` | Where do GPU threads actually execute? | SMs, warp schedulers, ready warps, mask traces, reconvergence | register limits → `occupancy`; addresses → `coalescing` |

Symbols. `book/notation.md` has none for hardware. Use the drafted roofline chapter's: W operations (FLOP), D bytes moved, P peak (FLOP/s), B bandwidth (byte/s), I = W/D (FLOP/byte). An older roofline plan wrote β for bandwidth; do not mix them. New here: L latency (seconds or clock cycles, say which), X throughput (items/s), n items in flight, η lane efficiency. B is the batch size in `book/notation.md`, so say once that it is bandwidth in these chapters and write b for a batch.

Units. 1 GB = 10⁹ bytes and 1 KB = 10³ bytes in rates; register files and caches are binary (64 K registers = 65,536). A fused multiply-add (FMA) counts as 2 FLOP.

## 1. Shared anchor: the roofline

Use this to link the satellites. The proof belongs to `roofline`.

**Statement.** A kernel does W FLOP and moves D bytes across one named memory boundary, on a machine with peak P and bandwidth B across that boundary. Then

t ≥ max(W/P, D/B), so W/t ≤ min(P, B·I), I = W/D.

*Proof.* Arithmetic alone needs W/P and transfer alone needs D/B; the run cannot end before either does. Divide W by the bound.

Conditions: P and B must be rates that cannot be exceeded; W, D, P and B must refer to the same units of work and the same boundary. It is an upper bound on speed, not a prediction. If nothing overlaps, t ≤ W/P + D/B ≤ 2 max(W/P, D/B), provided there is no other cost such as launch or latency (ours).

- **Compute limit and memory limit.** The two terms are equal at I* = P/B, the *ridge point*. Above I* the kernel is compute bound, below it memory bound.
- **Intensity.** [Williams, Waterman and Patterson](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf) (PDF p. 3) say *operational intensity*, FLOP per byte of DRAM traffic, counted after the caches. They avoid "arithmetic intensity" because it had meant traffic between processor and cache. Hennessy and Patterson use "arithmetic intensity" for the DRAM ratio (PDF p. 382). State which boundary D crosses.
- **Ceilings** (roofline paper, PDF pp. 4-5): a lower roof that stays until one optimisation is made. The paper's examples are CPU ones (instruction-level parallelism, SIMD, multiply-add mix, unit stride, affinity, prefetch). On a GPU, divergence lowers the reachable P, and too few warps or uncoalesced access lower the reachable B (ours).
- **A100 40 GB:** P = 19.5 TFLOP/s for FP32, 312 TFLOP/s for FP16 Tensor Cores, B = 1555 GB/s ([whitepaper](https://images.nvidia.com/aem-dam/en-zz/Solutions/data-center/nvidia-ampere-architecture-whitepaper.pdf), PDF pp. 15-16, 36-37). Ridge points 12.5 and 201 FLOP/byte. Doubling a float32 array (I = 0.125) is bounded by 0.19 TFLOP/s [check].
- **An experiment** ([Horace He, 2022](https://horace.io/brrr_intro.html)): repeated multiplication on an A100. Multiplication without addition peaks at 9.75 TFLOP/s. He reports memory limited below 32 repeats and compute limited above 64. The bound puts the knee at 50.2 [check].
- **CPU against GPU rooflines** (Hennessy and Patterson, PDF pp. 380-382, double precision, STREAM bandwidth): Core i7 920, 42.66 GFLOP/s and 16.4 GB/s, ridge 2.6; GTX 280, 78 GFLOP/s and 127 GB/s, ridge 0.6 [check].

## 2. Chapter: `throughput` (throughput and latency)

**Core statement (suggested).** Latency is the time one item takes; throughput is the number of items completed per unit time; the two are tied by the number in flight, so a machine can raise throughput without finishing any single item sooner.

### Definitions

Hennessy and Patterson, PDF p. 52 (printed 20) and p. 71 (39): throughput or bandwidth is the total work done in a given time; latency or response time is the time from start to completion of one event. A phone user wants response time, a warehouse operator throughput. "X has 1.3 times the throughput of Y" compares tasks per unit time, not the time of one task. [Lindholm et al. 2008](https://doi.org/10.1109/MM.2008.31) (PDF p. 11, printed 49) list latency tolerance among the marks of throughput applications: performance is the work completed in a unit of time.

### Little's law

Hennessy and Patterson, PDF pp. 877-878 (printed D-24, D-25): for a system in equilibrium that neither creates nor destroys tasks,

mean tasks in system = arrival rate × mean response time, n = X·L.

Their derivation: observe for time T, let N tasks complete and let A be the sum of their times in the system. Then n = A/T, L = A/N, X = N/T, and A/T = (A/N)(N/T). Conditions to state: long-run averages, same time unit, L includes queueing. It says nothing about the distribution of waits.

Consequences (ours): X = n/L, so with L fixed, throughput grows with concurrency until a resource saturates; past that point, more concurrency only raises L.

### Worked example: a batch (ours, invented numbers, label them so)

One processor runs a step in the time shown.

| batch b | step time | latency per example | throughput |
| --- | --- | --- | --- |
| 1 | 2 ms | 2 ms | 500 /s |
| 32 | 3 ms | 3 ms | 10,667 /s |
| 256 | 8 ms | 8 ms | 32,000 /s |

From b = 1 to 256, latency rises 4 times and throughput 64 times [check]. It answers the graph question: training counts examples per second. Caveat: a larger batch changes the optimiser's behaviour, which `sgd` and `effective-batch` own, and it costs memory.

### Latency and bandwidth of one transfer (ours)

A transfer of s bytes with one request outstanding takes t(s) = L + s/B, so its effective rate is s/(L + s/B). Half of B is reached at s = L·B, which is also the number of bytes that must be in flight to sustain B.

### Real numbers: V100

- Device-memory latency 375 cycles (L2 miss, TLB hit); L2 hit about 193; L1 hit 28: [Jia et al. 2018](https://arxiv.org/pdf/1804.06826), Figure 3.2, PDF p. 22. Conditions: pointer chase, V100. At 1.38 GHz, 375 cycles = 271.7 ns [check].
- Theoretical bandwidth 877 MHz × 2 × 4096 bit / 8 = 898 GB/s [check] (clock and bus, Table 3.1, PDF p. 21).
- Bytes in flight: 898 GB/s × 271.7 ns = 244 KB, or about 61,000 four-byte loads [check].
- One 4-byte load at a time gives 14.7 MB/s. One warp making one 128-byte load at a time gives 0.47 GB/s. A 4 KB transfer at a time gives 14.8 GB/s [check]. These are ours, from the model above.
- Measured: 750 against a theoretical 900, 83.3% (PDF pp. 34-35). The paper labels this GiB/s in Table 3.1 and GB/s in Figure 3.11; quote the ratio.
- Arithmetic: a dependent FMA takes 4 cycles (Table 4.1, PDF p. 40), yet an SM completes 64 FP32 FMAs per cycle ([CUDA Programming Guide 12.9](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#arithmetic-instructions), Table 7, compute capability 7.x). Latency 4 cycles, throughput 2 warp instructions per cycle, hence 8 in flight [check, ours].

### History and evidence

Latency has improved much more slowly than bandwidth: Hennessy and Patterson, Figure 1.9 (PDF p. 53), after Patterson 2004 ("Latency lags bandwidth", not opened): latency improved 8 to 91 times and bandwidth about 400 to 32,000 times across microprocessor, memory, network and disk milestones. Their rule of thumb: bandwidth grows by at least the square of the latency improvement (PDF p. 52).

### Where the reader goes wrong

- "A faster machine has lower latency." The batch table shows otherwise.
- "Throughput = 1/latency." True only at n = 1.
- "Add threads to go faster." Only until a roof of section 1 is reached.
- Check yourself: latency doubles and bandwidth is unchanged; how much concurrency is needed now? (Twice as much.)

### Figure

`figures/throughput/caqa-latency-lags-bandwidth.webp`. Alt: "Log-log plot of bandwidth improvement against latency improvement for processors, memory, networks and disks; every curve lies above the diagonal." Caption: "Every curve lies above the line of equal improvement, so bandwidth has grown much faster than latency has fallen. Hennessy and Patterson, Computer Architecture, 6th ed., Figure 1.9, after Patterson (2004)."

## 3. Chapter: `cpu-gpu` (CPU and GPU)

**Core statement (suggested).** A CPU spends much of its chip on making one thread finish soon; a GPU spends it on arithmetic lanes and the registers of waiting threads, which pays only when there is enough independent work to keep them busy.

### The two designs

- [CUDA Programming Guide 2.1](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#the-benefits-of-using-gpus): more GPU transistors go to data processing and fewer to data caching and flow control; the GPU hides memory latency with computation instead of relying on large caches.
- Guide, section 5 "Hardware Implementation": GPU instructions are issued in order, with no branch prediction or speculative execution, unlike CPU cores.
- [Lee et al. 2010](https://doi.org/10.1145/1815961.1816021) (PDF pp. 1, 4; printed 451, 454): a CPU core uses out-of-order superscalar execution and a branch predictor, which limits how many cores fit; a GPU gives up single-thread speed and clock rate for more units. The CPU keeps working sets in large caches with hardware prefetch; the GPU runs hundreds of thread contexts to hide latency.
- Hennessy and Patterson, PDF p. 360: area that a system processor gives to large L2 and L3 caches goes to compute and registers on a GPU. Recent GPUs do have caches, which lower the number of threads needed.
- CUDA Best Practices Guide 12.9: CPU thread context switches are slow and expensive; a GPU switches warps because their state stays resident ([guide](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-best-practices-guide/index.html)).

**Do not say** that a CPU is serial. The Core i7-960 has 4 cores with 4-wide single-precision SIMD and ran best with 8 threads (Lee, PDF pp. 4-5). Do not count GPU "cores" as CPU cores: they are lanes (Hennessy and Patterson, PDF p. 368). Their comparison of the two is Figure 4.23 (PDF p. 367): SIMD processors 4-8 against 8-32, lanes per processor 2-4 against up to 64, hardware SIMD threads 2-4 against up to 64.

### Evidence: how much faster?

Lee et al. (all Intel authors, say so) tuned 14 kernels on both a Core i7-960 and a GTX 280, both bought in 2009, excluding host-to-device transfer time (PDF p. 5).

| Chip | cores or SMs | GHz | transistors | GB/s | peak SP SIMD GFLOP/s | peak DP SIMD |
| --- | --- | --- | --- | --- | --- | --- |
| Core i7-960 | 4 | 3.2 | 0.7 B | 32 | 102.4 | 51.2 |
| GTX 280 | 30 | 1.3 | 1.4 B | 141 | 311.1 (933.1 rare case) | 77.8 |

- Geometric mean GPU/CPU ratio 2.5; GJK 15.2; Solv 0.5 and Sort 0.8, where the CPU wins (Table 3, PDF p. 6) [check].
- Bandwidth-bound kernels follow the bandwidth ratio: SAXPY 5.3, LBM 5.0. Sparse matrix-vector product only 1.9, since the CPU keeps the vectors in cache (PDF p. 6).
- Compute-bound SGEMM, convolution and FFT: 2.8 to 4 (PDF p. 6).
- Source slips: the text says the bandwidth ratio is about 4.7; Table 2 gives 141/32 = 4.4 [check]. Figure 1 labels GJK 14.9; Table 3 gives 15.2.

This is one old pair of chips. It does not give a ratio for current hardware. Its lesson is the method: compare tuned code and name the binding resource.

### Offload cost (ours)

Take SAXPY, y ← a·x + y in float32: 12 bytes of memory traffic per element. Use Lee's measured 16.8 GB/s (CPU) and 88.8 GB/s (GPU). If x and y start in host memory and the result returns, 12 bytes per element also cross the host link at rate b, and nothing overlaps. The GPU wins only if 12/88.8 + 12/b < 12/16.8, that is b > 20.7 GB/s [check]. At an assumed 16 GB/s the offload takes 0.885 ns per element against 0.714 ns on the CPU. At the roughly 12 GB/s the same guide reports for pinned transfers, it takes 1.135 ns [check]. If the data already live on the device, the GPU wins by 5.3. 16 GB/s is the PCIe 3.0 ×16 figure (Best Practices Guide; also Hennessy and Patterson, PDF p. 379); the measurement and the link are from different setups, so call it an illustration.

Amdahl's law limits the whole program by its serial part (Lee, PDF p. 2).

### Where the reader goes wrong

- "GPUs are 100 times faster." See the table; many such claims compared tuned GPU code with untuned CPU code (Lee, PDF p. 5).
- "More parallel hardware always wins." Short, branchy, synchronising or small-data work need not.
- Check yourself: a kernel with I = 0.5 FLOP/byte on the two CAQA rooflines of section 1: which roof binds on each, and what is the ratio? (Both memory: 0.5 × 16.4 = 8.2 and 0.5 × 127 = 63.5 GFLOP/s, ratio 7.7.) Ours.

### Figures

1. `figures/cpu-gpu/nvidia-transistor-budget.webp`. Alt: "Two schematics: a CPU with four cores, large control blocks and three cache levels, and a GPU with rows of many small compute cells and one shared L2." Caption: "Compare the area for control and cache with the area for arithmetic. A schematic, not to scale. NVIDIA, CUDA C++ Programming Guide 12.9, Figure 1."
2. `figures/cpu-gpu/lee-kernel-ratios.webp`. Alt: "Bar chart of GTX 280 performance relative to Core i7 for 14 kernels, from 0.5 to 14.9, geometric mean 2.5." Caption: "The ratio depends on the kernel, and two bars lie below one. 2009 hardware, transfer time excluded. Lee et al. (2010), Figure 1."

## 4. Chapter: `simt` (SIMT execution)

**Core statement (suggested).** The programmer writes one thread; the hardware issues one instruction for a warp of 32 threads, each with its own registers, and disables the lanes that are not on the current path.

### Threads, warps, lanes

- A warp has 32 threads of consecutive IDs; the first holds thread 0. A block of T threads has ⌈T/32⌉ warps ([Programming Guide, SIMT architecture](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#simt-architecture) and section 5.2). For a one-dimensional block, warp = threadIdx.x / 32 and lane = threadIdx.x % 32 (ours).
- T = 100 gives 4 warps and fills 100 of 128 lanes, 78% [check, ours].
- Worked mapping (Hennessy and Patterson, PDF pp. 347-349): an 8192-element vector multiply; 16 blocks of 512 elements, 16 warps per block, 32 elements per instruction. 512 is the example's choice; the block limit is 1024.
- The word "warp" comes from weaving (Lindholm, PDF p. 6; Programming Guide).

| Hennessy and Patterson | NVIDIA |
| --- | --- |
| thread of SIMD instructions | warp |
| SIMD lane | thread processor, "CUDA core" |
| multithreaded SIMD processor | streaming multiprocessor (SM) |
| SIMD thread scheduler | warp scheduler |
| local memory | shared memory |

Source: PDF pp. 346 and 368. Use NVIDIA's terms. NVIDIA's "local memory" is something else: per-thread storage in device memory.

### SIMD against SIMT

SIMD exposes the vector width to the software; a SIMT instruction specifies the execution and branching of one thread (Lindholm, PDF p. 6; Programming Guide). Vector machines need software to pack loads into vectors and to manage masks; in SIMT the hardware does it. The programmer may ignore warps for correctness, with the exceptions in `warps`, but not for speed. History: Lindholm et al. name SIMT for the Tesla architecture ("we call"), 2008, with 24 warps of 32 threads per SM and 8 scalar units, so one warp instruction took two groups of 16 over four cycles (PDF pp. 6-7).

### Divergence

A data-dependent branch on which lanes of one warp disagree makes the warp execute each path taken, one after the other, with the other lanes disabled. Different warps are independent (Lindholm, PDF p. 6; Programming Guide).

**Lane efficiency** (ours): η = (active lane-instructions)/(32 × instructions issued).

- k lanes run a instructions and 32 − k run b, with 0 < k < 32: η = (ka + (32 − k)b)/(32(a + b)).
- a = b gives η = 1/2 for every such k [check]. If k = 0 or 32 the warp does not diverge and η = 1.
- k = 1, a = 100, b = 10: η = 11.6%. k = 31: 88.4% [check].
- Nested: m levels of equal-length paths, all taken, give η = 2⁻ᵐ: 50%, 25%, 12.5% (Hennessy and Patterson, PDF p. 356). Their "50% or less" assumes the warp diverges.

**A rare branch is not rare for a warp** (ours). Let each lane take a path independently with probability p. The warp diverges with probability 1 − p³² − (1 − p)³². For p = 0.01 this is 27.5%, for p = 0.001 it is 3.2%, for p = 0.1 it is 96.6% [check]. With a rare path of 100 instructions and a common path of 10, a warp issues on average a(1 − (1 − p)³²) + b(1 − p³²) = 37.5 instructions at p = 0.01, while one thread alone averages 10.9 [check]. Independence is the assumption: neighbouring data are often correlated, which can help or hurt.

**What to do.** Make the condition constant across a warp, for example a function of threadIdx/32, so no warp diverges ([Control flow instructions](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#control-flow-instructions)). Group data that take the same path (ours). The compiler may replace a short branch by predication: every instruction is then scheduled, and those with a false predicate write nothing and read no operands (same section). Unanimous branches can skip the untaken side (Hennessy and Patterson, PDF pp. 356-357).

**Link to the roofline** (ours). If arithmetic issue dominates the time, divergence acts as a ceiling ηP below P. It does not change B.

### Evidence

- One eigenvalue kernel with deep nesting: about 82% of issues had 29 to 32 of 32 mask bits set (Hennessy and Patterson, PDF p. 358). One code; no general rate.
- Simulation: [Fung et al. 2007](https://people.ece.ubc.ca/~aamodt/publications/papers/wwlfung.micro2007.pdf) (PDF p. 1): reconverging at the immediate post-dominator was 93.4% faster than not reconverging, and regrouping threads into new warps added 20.7% at an estimated 4.7% area. A simulator, not NVIDIA hardware.

### Where the reader goes wrong

- "32 threads run 32 different programs at full speed." They may, at up to 1/32 of the rate (ours, the limit of η).
- "Any if statement costs half." Only if lanes of one warp disagree and the paths are equally long.
- Check yourself: thread t branches on t < 512 in a block of 1024. Does any warp diverge? (No, 512 is a multiple of 32.) On t % 2? (Every warp.)

### Figure

`figures/simt/lindholm-warp-scheduling.webp`. Alt: "A scheduler sends one instruction at a time to all lanes of a chosen warp; warps 8, 1 and 3 take turns." Caption: "Each row is one instruction issued to a whole warp, and the warps take turns in an order that is not fixed by their numbers. Lindholm et al., NVIDIA Tesla (IEEE Micro, 2008), Figure 4." Use it to introduce the unit of issue; `warps` may refer back.

## 5. Chapter: `warps` (warps and SMs)

**Core statement (suggested).** A block lives on one SM, which keeps the state of all its warps on chip; each warp scheduler issues, cycle by cycle, an instruction of some ready warp, so one warp's wait is filled by another's work.

### The SM

- Blocks go to SMs with free capacity; a block's threads run on one SM; new blocks start as old ones end ([Programming Guide](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#hardware-multithreading), section 5).
- State (program counters, registers) stays on chip for the warp's lifetime, so switching has no cost. At each issue time a scheduler picks a warp with threads ready for their next instruction (section 5.2).
- Compute capability 7.x (V100 is 7.0): 4 warp schedulers, warps divided statically among them, each issuing one instruction for one ready warp if any ([section on 7.x](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#compute-capability-7-x)). Capability 8.0 (A100) also has 4.
- Limits, capability 7.0 and 8.0 (Table 28): 64 warps, 2048 threads and 32 blocks resident per SM; 65,536 32-bit registers per SM; 255 per thread; 1024 threads per block. Other capabilities differ, so name the one meant. `occupancy` owns the register arithmetic.

### How many warps hide a wait

- Guide, [multiprocessor level](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#multiprocessor-level): with latency L cycles and instructions of maximum throughput, 4L instructions hide it on 7.x and 8.x. With L = 4 for arithmetic, 16 warps.
- That count assumes one instruction per scheduler per cycle. FP32 FMA completes 64 results per cycle per SM, two warp instructions, so 8 warps with independent FMAs fill it (ours, from Table 7) [check].
- Off-chip operands cost hundreds of cycles (same section; Best Practices Guide, memory instructions). More warps are needed when there are few arithmetic instructions per memory access.

**A one-scheduler model** (ours). Each of n warps issues m one-cycle instructions, then waits L cycles. If the scheduler stays on a warp until it stalls, the busy fraction is min(1, nm/(m + L)), so it stays busy when n ≥ 1 + L/m.

| L = 375, m | warps per scheduler needed | busy with 16 per scheduler |
| --- | --- | --- |
| 25 | 16 (64 per SM) | 100% |
| 10 | 39 (156 per SM, over the limit of 64) | 41.6% |

[check]. Assumptions: independent warps, no bandwidth limit, and this policy. Rotating warps every cycle makes their loads bunch together: with m = 25, 8 warps give 35% instead of 50%, and 16 give 53% instead of 100% (same script) [check]. The hardware's selection policy is not specified in the sources read, so the formula is an upper estimate. The bandwidth roof still applies.

### Trace a branch

(ours) A block of 32 threads runs `A; if (t < 4) B; else { if (t % 2) C; else D; } E`, one instruction each.

| instruction | active mask (bit t = lane t) | lanes |
| --- | --- | --- |
| A | 0xffffffff | 32 |
| B | 0x0000000f | 4 |
| C | 0xaaaaaaa0 | 14 |
| D | 0x55555550 | 14 |
| E | 0xffffffff | 32 |

Five issues, 96 of 160 lane slots, η = 60% [check]. The order of B, C and D is the hardware's choice.

**Before Volta** (up to Pascal): one program counter per warp plus an active mask; the old mask is kept until the warp reconverges, usually at the end of the branch ([Volta whitepaper](https://images.nvidia.com/content/volta-architecture/pdf/volta-architecture-whitepaper.pdf), PDF p. 31). The mechanism is a stack of (reconvergence address, target, mask) entries (Hennessy and Patterson, PDF pp. 355-356; Fung, Figure 5, PDF p. 4; Lindholm, PDF p. 6). Fung's simulator reconverges at the immediate post-dominator, the first block that every path to the exit must pass (PDF p. 5); do not claim NVIDIA uses exactly that rule.

**Volta onward** (2017): per-thread program counter and call stack; a schedule optimiser groups threads of a warp that are at the same instruction (whitepaper, PDF p. 32). The whitepaper calls GV100 the first GPU with this (PDF p. 31).

- Statements from the two sides may now interleave. Execution is still SIMT: in one cycle the lanes that execute, execute the same instruction (PDF p. 32). So divergence still costs lanes.
- Reconvergence is not promised for a statement that might communicate (PDF p. 33). `__syncwarp()` makes the named lanes wait for each other and orders their memory accesses ([synchronisation functions](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#synchronization-functions)).
- Code that assumed a warp runs in lockstep can now give wrong results; so can warp intrinsics without the `_sync` suffix ([independent thread scheduling](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-c-programming-guide/index.html#independent-thread-scheduling-7-x)).
- Before Volta, a lane holding a lock and lanes of its warp spinning on it could deadlock; per-thread scheduling lets the holder progress, though spinning lanes can slow it (PDF pp. 31, 34).

### Where the reader goes wrong

- "A warp that waits blocks the SM." Another ready warp issues.
- "Switching warps costs like an operating-system switch."
- "Independent thread scheduling removed divergence." It changed ordering and progress.
- "Threads of a warp are synchronised, so no barrier is needed." Wrong from Volta on.
- Check yourself: in the trace, replace `t % 2` by `t < 18`. What is η? (Same count of issues, C and D have 14 lanes each, 60%.) Ours.

### Figures

1. `figures/warps/volta-serialised-branches.webp`. Alt: "Code with an if and else, and a timeline where four lanes run A and B, then the other four run X and Y, then all run Z." Caption: "Up to Pascal the two sides run one after the other with half the lanes idle, then the warp reconverges. The drawing has 8 lanes, so the condition splits it in half; in a warp of 32 it takes 4 lanes. NVIDIA Volta whitepaper (2017), Figure 20." In this drawing the lower group runs A and B; do not read lane position as lane number.
2. `figures/warps/volta-independent-scheduling.webp`. Alt: "Two timelines: statements of the two branches interleave; adding a warp barrier brings all lanes together at the end." Caption: "Top: from Volta, the two sides may interleave and Z need not run together. Bottom: `__syncwarp()` after Z makes every lane arrive before any continues. NVIDIA Volta whitepaper (2017), Figures 22 and 23." In the bottom panel Z itself still runs in two halves.

## 6. Figure licences

All files are in `public/figures/<chapter>/`, under 60 KB, checked at 358 px wide (axis labels of the CAQA plot and the CPU/GPU schematic are small but readable). **None has an open licence that I found.** They are credited excerpts; the owner decides. Each can be redrawn as inline SVG, as `roofline.mdx` does; the CPU/GPU ratios, the branch timelines and the mask trace are fully given above.

| File | Rights holder and gap |
| --- | --- |
| `throughput/caqa-latency-lags-bandwidth.webp` | Elsevier textbook; no reuse licence |
| `cpu-gpu/nvidia-transistor-budget.webp` | NVIDIA documentation; no reuse licence found (legal notice not reviewed). Transparency was flattened onto white |
| `cpu-gpu/lee-kernel-ratios.webp` | © ACM 2010; personal or classroom copies only |
| `simt/lindholm-warp-scheduling.webp` | © IEEE 2008. The photo at the top of the figure was cropped out |
| `warps/volta-serialised-branches.webp` | © NVIDIA 2017, all rights reserved. Code and timeline restacked for phone width |
| `warps/volta-independent-scheduling.webp` | Same. Two timelines stacked, code blocks left out |

No roofline paper figure was added: its notice forbids republishing without permission, and the drafted chapter has its own plot.

## 7. Limits, gaps and source slips

- Not opened: Garland and Kirk, "Understanding throughput-oriented architectures" ([CACM 2010](https://doi.org/10.1145/1839676.1839694)), the natural second source for `throughput` and `cpu-gpu`; no free copy found. Little's 1961 paper. Patterson 2004.
- Second textbook: none on hand for the GPU material beyond Hennessy and Patterson, whose examples are Pascal (2017) and older. Their branch mechanism predates independent thread scheduling and does not mention it in the pages read.
- Vendor behaviour here is from CUDA 12.9 documentation and applies to NVIDIA GPUs. Scheduling order and reconvergence points are not guaranteed.
- V100 latencies are one study's microbenchmarks. A100 latency was not found; do not reuse 375 cycles for it.
- Roofline paper, PDF p. 4, says the Opteron X2 ridge is at 1.0; its own 17.6 GFLOP/s and 15 GB/s give 1.17 [check].
- Hennessy and Patterson, Figure 4.28 caption (PDF p. 381), says "512 DP" for the GTX 280 where single precision is meant.
- Copies used: Lindholm and Lee from university course mirrors (UMass, Maryland); cite the DOIs. CAQA is the local book, so it has no link.
- Saved sources: `library/papers/{volta-wp,volta-latency,fung07,lindholm08,lee10,cuda-pg,brrr}/`; `roofline-paper`, `ampere` and `caqa` were already present.
- `book/sources.json` has no entry yet for the Programming Guide, the Volta whitepaper, Lindholm, Lee, Fung or Hennessy and Patterson. Whoever drafts must add them.

## 8. Notes from the old roofline plan

- A100 bytes in flight: 1555 GB/s times an assumed 400 ns is 622 KB. No measured A100 latency was found.
- With k resources that can each reach their peak, overlap gains at most a factor k over running them one after another.
- Pages: `roofline-paper` pp. 9-10 (fallacies); `eecs1985` (library `kung85`) pp. 2-3 (balance, the theory source); Hennessy and Patterson PDF pp. 339-342 (roofline) and p. 61 (energy).
