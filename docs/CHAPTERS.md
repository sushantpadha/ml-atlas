# Chapter plans

## scaling

Why does changing width sharpen attention? Independent products add variance. Hold a three-key row at one standard deviation on either side of zero and plot both softmax rows. Separate typical spread from a bound on the maximum.

Vaswani et al., section 3.2.1, equation 1 and footnote 4 give the scaled lookup, saturation motivation and independence argument. checks/scaling.py verifies the example, derivative and variance. The figure plots the illustrative scores directly.

## online-softmax

How do we combine tiles when the maximum changes? Rescale the old mass before adding the new one. Step through scores 2, 1 and 4 and show what a missing correction does. Separate a streaming normaliser from a streaming probability vector.

Milakov and Gimelshein, Algorithm 3 gives the running maximum and denominator and the second pass for probabilities. Dao et al., Algorithm 1 combines partial attention outputs. Use an unnormalised vector numerator here. Compare against direct softmax and its gradients in checks/online-softmax.py.

## memory

How much fast memory does one thread own? Divide each level of an A100 by its SMs and threads. Then make 8 passes over an array in two orders and count the bytes fetched. Correct the belief that latency is the whole cost and that local memory is close.

The A100 whitepaper Table 4 gives the sizes. Jia et al. Table 3.1 and Figure 3.2 give V100 latencies of 19, 28, about 193 and about 375 cycles. checks/memory.py verifies the shares and simulates a least recently used cache.

## bandwidth

What is the least time a kernel can take if it touches these bytes? Sweep an A100 once, then copy a billion floats at several levels. Derive the peak from wires and clock. Correct the habit of timing a GPU without waiting for it.

The A100 whitepaper gives the interface width, memory clock and L2 bytes per clock. The T4 datasheet (December 2018) and the H100 page (opened December 2026) give their rates. Jia et al. section 3.7 measures 750 of 900 on a V100. The Best Practices Guide gives 16 GB/s for PCIe gen 3. checks/bandwidth.py verifies each time and runs the copy timer on a CPU.

## arithmetic-intensity

Which kernels gain from faster memory? Count FLOPs and bytes for four kernels, then recount a matrix product with tiles. Compare with the balance point of an A100. Correct the belief that intensity belongs to an algorithm, whatever its order.

Williams et al. define operational intensity as operations per byte of DRAM traffic and count bytes after the caches. The Scaling Book roofline chapter gives the matrix product and a tiled version in a footnote. checks/arithmetic-intensity.py counts words tile by tile and compares with the closed form.

## roofline

Which limit does a kernel hit first? Plot four kernels under the A100 roof. Predict the knee in Horace He's repeated multiplication experiment before giving his result. Correct the belief that higher FLOPS always means a faster program.

Williams et al. give the bound, the ridge point and the ceilings. The Scaling Book gives the maximum and sum bounds. Horace He reports 9.75 TFLOPS for multiplications alone and a change of regime between 32 and 64. checks/roofline.py computes the bounds, the knee and the coordinates of the figure.

## occupancy

How many waiting warps does it take to keep memory busy? Apply Little's law to a V100 and get about 24 warps per SM. Count the warps that fit for four register budgets. Correct the belief that more occupancy is always faster.

The Best Practices Guide gives 65536 registers, 2048 threads per SM, the definition of occupancy and the statement that low occupancy always interferes with hiding latency. Jia et al. give 375 cycles, 1380 MHz, 80 SMs and a 4 cycle dependent latency. checks/occupancy.py computes the table and simulates a memory that accepts one load per step.

## coalescing

How many bytes does a warp really fetch? Count 32 byte packets for four index patterns. Show arrays of structs as a stride. Correct the belief that a misaligned read always costs its predicted share, since neighbouring warps can reuse cache lines.

The CUDA Best Practices Guide, Coalesced Access to Global Memory, gives the packet size, the four, five and eight packet cases, permuted accesses, and the V100 measurement of about 90% where 80% was expected. checks/coalescing.py counts distinct segments for each pattern.

## gpu-tiled-matmul

How often does a loaded entry get used before it is thrown away? Count the traffic of one thread per output for 4096 by 4096 matrices, then share tiles inside a block. Pick the tile from the balance point. Correct the belief that shared memory helps by being fast.

The CUDA Best Practices Guide, Shared Memory in Matrix Multiplication, gives the kernel structure with tiles as wide as a warp, both barriers and the V100 bandwidths 119.9, 144.4 and 195.5 GB/s. checks/gpu-tiled-matmul.py runs the block loop on a CPU, compares with a direct product and counts loads.

## tensor-cores

Why is a matrix unit so much faster than ordinary cores? Count register reads for one 8 by 4 by 8 product. Derive 312 TFLOPS from the clock and price one percent of non-matrix work. Correct the belief that a faster unit speeds up the whole model.

The A100 whitepaper gives the 8 by 4 by 8 product per clock, four tensor cores per SM, the clock and both peaks. The Scaling Book GPU chapter gives 256, 512 and 1024 operations per clock for three generations and the rule in tokens per read of the weights. checks/tensor-cores.py verifies the peaks, the tile size and the slowdown.

## precision

Why not store everything in 16 bits? Compare the two short formats, then add a step of 0.0001 to a weight of one a thousand times. Budget a model with 100 million weights. Correct the belief that mixed precision halves all memory.

Micikevicius et al. section 3.1 gives the master copy and notes that activations dominate training memory. Section 3.3 gives accumulation in float32. The autocast docstring in PyTorch 2.16 describes regions. checks/precision.py verifies the gaps, the rounding thresholds, the frozen weight, the types of an autocast layer and the memory table.

## loss-scaling

Why do some float16 gradients come out as zero? Multiply two values of 0.0001. Slide the whole range up by scaling the loss, then follow a scaler that starts too high. Correct the habit of clipping before unscaling.

Micikevicius et al. section 3.2 gives loss scaling, the limit at 2 to the minus 24 and the 5% of gradients below it. The GradScaler docstring in PyTorch 2.16 gives the defaults 65536, 2, 0.5 and 2000 and the skipped steps. checks/loss-scaling.py shows the lost product, the linearity of gradients, the four skipped steps and the figure coordinates.

## checkpointing

Why does training need so much more memory than evaluation? Compare saving 16 layer inputs, saving one and saving every fourth. Estimate a small ViT and cut it at the block inputs. Correct the beliefs that checkpointing helps with weights and that more groups cost more time.

Chen et al. give the split into k groups, the square root and about 30% extra time. The Scaling Book counts 20 saved tables per block, 7 with only the large products and 1 per block. The docstring in PyTorch 2.16 describes the preserved random state. checks/checkpointing.py simulates the schedules and compares gradients.

## accumulation

Can a card that fits 8 examples take the step of a batch of 32? Average four gradients in pairs, then split them three and one. Show that a CLIP loss on one pair is exactly zero. Correct the beliefs that accumulation speeds up training and that it works for any loss.

The identity follows from linearity and needs no source. The PyTorch AMP examples define the effective batch as the batch per iteration times the iterations. checks/accumulation.py compares full and accumulated gradients for equal and unequal splits, shows batch norm failing and the zero loss of a single pair.

## effective-batch

Which comparisons go missing when a contrastive batch is split? Shade 256 of 1024 cells, compare the loss of a blind guesser, then rebuild the exact gradient from cached embedding gradients. Correct the belief that effective batch size means the same thing for every loss.

Gao et al. say that accumulation cannot emulate a large batch because chunks have fewer in-batch negatives, give the four steps and report 20% more time. The OpenCLIP README describes accum-freq with two forward passes per example. checks/effective-batch.py compares the full, cached and plainly accumulated gradients of two small towers.

## attention-io

Why did attention run far below the peak of a matrix product? List the reads and writes of three kernels for one head of 4096 tokens. Find that intensity stops at half the head width. Correct the belief that fewer operations mean less time.

Dao et al. section 1 and Figure 2 give 66.6 and 75.2 GFLOPs, 40.3 and 4.4 GB of traffic, and 41.7 and 7.3 ms. They note that many approximate methods do not improve wall-clock time. checks/attention-io.py counts the traffic from the shapes and compares both limits on an A100.

## attention-matrix

Can the score matrix stay in fast memory? Compare the square with the on-chip memory of one SM and of the whole A100, and with the strips that produce it. Correct the belief that a large intermediate has to be stored because it is needed.

Dao et al. sections 1 and 2.1 give 192 KB per SM and the quadratic memory of standard attention. The rest follows from shapes. checks/attention-matrix.py computes the longest text that fits, the ratio to the inputs, the figure and the rank of scores and weights.

## attention-tiling

How can one SM compute output rows without holding their scores? Drop the softmax for one chapter and tile the two products. Count the repeated loads of keys and values. Correct the belief that a large intermediate forces large storage, and end on the step that does not tile.

Dao et al. section 3.1 gives the blocks, and Theorem 2 and Proposition 3 give the order N squared d squared over M and its lower bound. checks/attention-tiling.py compares tiled and direct products, counts words and checks the space per SM.

## softmax-tiling-problem

What does a tile need to know before it can finish its share of a softmax? Cut a row of four scores in two and compare local and true weights. Reduce the damage to one missing number. Try three escapes, the last of which leads to the running maximum. Correct the belief that tiles can be normalised alone and averaged.

Dao et al. section 3.1 states that the softmax couples the columns of the scores and turns to scaling factors. Milakov and Gimelshein describe the passes needed for a stable softmax. checks/softmax-tiling-problem.py verifies the table, the factor and the overflow limits.

## flashattention

What does one SM have to remember between tiles? Assemble tiling and online softmax into one loop for 128 queries. Time a single step against an SM's share of the arithmetic, the device memory and the L2 cache. Correct the beliefs that FlashAttention approximates and that it makes attention linear in time.

Dao et al. Algorithm 1 gives the loop with a normalised partial output, Theorem 1 the linear extra memory, Theorem 2 the traffic, and Figure 2 the measurements. The A100 whitepaper gives the rates. checks/flashattention.py compares with PyTorch attention with and without a causal mask, tests large scores and shows which rows a missing correction breaks.

## flashattention-backward

What is the least that forward must save so that backward can rebuild any patch? Two numbers per query. Derive the score gradient and show that its row sum is a dot product of the output with its gradient. Correct the belief that recomputation always costs time.

Dao et al. appendix B.2 gives the gradients and D, Algorithm 4 the tiled loop, and section 3.1 the remark that recomputation speeds up the backward pass. checks/flashattention-backward.py rebuilds patches from m and z and compares dQ, dK and dV with autograd.

## flashattention-2

If traffic is solved, why does the kernel run at 40% of the peak? Weigh one tile by the 16 to 1 ratio of the two kinds of cores, count thread blocks for a small batch, then cut a patch between warps in two ways. Correct the belief that a tiny share of operations takes a tiny share of time.

Dao, FlashAttention-2, section 3.1 gives the ratio of 16 and the unscaled output, section 3.2 one block per head and the 108 SMs, section 3.3 the two cuts, and Table 1 the training rates 225, 175 and 80. The abstract gives 25 to 40% and 50 to 73%. checks/flashattention-2.py verifies the counts and both cuts.

## flashattention-3

Why does the same kernel use 35% of a newer chip? Draw products and softmax as bars and let two teams overlap them. Add a copy unit that fetches ahead. Rotate queries and keys before rounding to 8 bits. Correct the belief that a faster chip speeds up old kernels in proportion.

Shah et al. give 35% for FlashAttention-2 on an H100, the ping-pong gain from 570 to 620 to 640 TFLOPS, the ablation 661, 582 and 570, the peak of 740 at 75%, and the FP8 errors 0.024 and 0.0091. checks/flashattention-3.py simulates both schedules, verifies the rotation identity and compares 8-bit errors on data with one large feature.

## flashattention-later

What happens to a tuned kernel when only one unit gets faster? Count the cycles of products and exponentials for one patch on two chips. Close with five questions for comparing attention kernels. Correct the habit of comparing headline speedups.

The FlashAttention-4 post gives 8192 operations, 16 exponentials and 128 bytes per cycle and SM on a B200, 1024, 1024 and 768 cycles for one patch, and 1605 TFLOPS at 71%. The H100 column is computed. checks/flashattention-later.py verifies the cycles and tests the cubic polynomial.

## triton

Which choices in a kernel need judgement and which only need patience? Split them between author and compiler. Fuse a softmax and count its traffic, then write the FlashAttention loop. Correct the belief that a higher level language must hide the tile size.

OpenAI's post gives the block model and the table of who decides. The softmax tutorial counts 8MN + 4M against 2MN and expects a factor of four. The matmul tutorial gives grouping with 90 and 54 loads. checks/triton.py extracts both kernels from the chapter and runs them in Triton's interpreter on a CPU when Triton is installed.

## torch-compile

Why does a chain of three small operations cost six trips to memory? Fuse them and count again. Record two functions with a fake back end to see a graph break. Correct the beliefs that compiling helps every model equally and that a data-dependent branch is an error.

Ansel et al. sections 3.3 and 3.8 describe guards and graph breaks, the abstract gives 2.27 and 1.41, and Table 4 the ablation from 1.91 to 1.68. Horace He gives 280 thousand operations per second and the fused cosine. checks/torch-compile.py counts graphs and recompilations with PyTorch 2.16 on a CPU.

## profiling

Which of the explanations in this part applies to your program? Ask whether the GPU is busy, which kernels take the time and what limits the largest. Separate a fixed cost from two timings. Correct the belief that high utilisation in nvidia-smi means fast kernels.

Horace He gives the doubled batch test, the gaps in the timeline and the meaning of GPU-Util. The Nsight Compute guide covers roofline charts, warp states, replay and serialised kernels. checks/profiling.py runs the PyTorch profiler on a CPU and verifies the fit and Amdahl's law.

## interconnects

How expensive is a byte that leaves the card? List four paths of an H100 with their price in missed operations. Add the start-up time of a message. Correct the habits of reading 900 GB/s as one direction and of planning with peak rates for small messages.

NVIDIA's H100 page gives 3.35 TB/s, 900 GB/s and 128 GB/s. The Scaling Book GPU chapter gives 450 GB/s per direction, eight 400 Gbit/s cards per server, and measured all-reduce rates of about 150 and 370 GB/s. checks/interconnects.py verifies the table and the half-bandwidth size.

## collectives

How can many GPUs share a sum without a bottleneck? Replace a central adder by a ring and follow three vectors through four steps. Split the all-reduce into its two halves. Correct the belief that adding GPUs makes an all-reduce proportionally slower.

Patarasuk and Yuan give the lower bound of about twice the message and N minus 1 rounds for each half. The Scaling Book GPU chapter gives the costs of all four operations and the 30% gain from switches that add. checks/collectives.py simulates the ring, checks every state in the table and counts the numbers sent.

## data-parallel

When do eight GPUs train eight times as fast? Average gradients of equal copies and compare the all-reduce with the backward pass. The model size cancels and leaves a number of tokens per GPU. Correct the beliefs that weights must be sent and that more GPUs allow larger models.

The Scaling Book GPU chapter derives the limit of C over W tokens and discusses Llama 3 with 16 million tokens on 16000 GPUs. ZeRO section 1 gives 16 bytes per weight. The DistributedDataParallel docstring in PyTorch 2.16 describes the initial broadcast. checks/data-parallel.py trains three copies and one large-batch model side by side.

## tensor-parallel

How do you cut a layer so that GPUs talk as little as possible? Cut the first matrix by outputs and the second by inputs, so one sum closes the block. Find the largest number of GPUs. Correct the belief that a larger batch hides this traffic.

Megatron-LM section 3 gives both cuts, the remark on GELU of a sum, the heads, the vocabulary and the four all-reduces per layer. The Scaling Book gives the limit F W / C and the example with F near 28000. checks/tensor-parallel.py compares split and whole layers, their gradients, split heads and a split vocabulary loss.

## pipeline-parallel

If handing over activations is so cheap, why do four GPUs not run four times as fast? Send eight microbatches through four stages and count the empty slots. Then ask what each stage must keep. Correct the belief that pipelining speeds up a single batch.

GPipe gives microbatches, the idle share (K - 1) / (M + K - 1), the rule of 4 K microbatches, recomputation and Table 2. The Scaling Book gives the communication cost and the layout of Llama 3. checks/pipeline-parallel.py simulates the schedule and runs a four stage network with recomputation, comparing gradients with a full batch.

## expert-parallel

Where should 64 experts live when each token uses 4? Show why copies are wasteful, then move tokens to experts and back. Derive the condition on the width of an expert. Correct the belief that sparse arithmetic makes a mixture cheap to train on many GPUs.

The Scaling Book GPU chapter gives the factor E / k for data parallelism, the cost of the all-to-all, the conditions on F and the remark on DeepSeek-V3. checks/expert-parallel.py routes tokens between four simulated GPUs, compares with a direct evaluation and measures the load.

## zero

Why store the optimiser state eight times if one weight's update needs only that weight? Put the update between the two halves of an all-reduce. Compute the largest model for each stage. Correct the beliefs that sharding the optimiser costs traffic and that ZeRO changes the training step.

Rajbhandari et al. give 16 bytes per weight, the formulas for three stages, the example 120, 31.4, 16.6 and 1.9 GB, and volumes of 2 and 3 times the parameters. checks/zero.py reproduces the example and runs a sharded Adam next to a whole one.

## fsdp

How can a GPU compute with weights it does not hold? Gather one layer, use it, free it. Count the extra memory for 7 billion weights in 32 layers. Draw the forward pass with and without early gathers. Correct the beliefs that prefetching removes the communication limit and that wrapping the whole model once is enough.

Zhao et al. describe units, resharding after the forward pass, prefetching and the results on T5 and a 175 billion model. The docstring of fully_shard in PyTorch 2.16 gives the order of calls and the default for the root. checks/fsdp.py simulates the timeline and compares a sharded step with an ordinary one.

## tour

What should survive compression? Keep the relative image and caption preferences. Move one caption between two nearby images and inspect rows and columns. Correct the belief that a student must copy coordinates or that accuracy alone captures its preferences.

Radford et al., section 2.3 and Figure 3 cover normalisation and symmetric matching. Wu et al., sections 3.1 to 3.3 introduce affinity mimicking, inheritance and progressive distillation. Use invented unit vectors and a classroom scale, with no training implementation. checks/tour.py verifies all scores and the effect of a shared rotation.

## shapes

What can a shape check miss? A singleton tells PyTorch which axis reuses an entry. Compare a per-example offset with a per-token offset when B and N coincide. Highlight the cells that change. Break the coincidence in the test.

PyTorch 2.16 Broadcasting semantics, General semantics, covers right alignment, singleton expansion and compatibility. Verify the two broadcasts, storage, reduction and padding example with checks/shapes.py on CPU.

## dot

When does a larger score mean a better match? Draw a candidate's shadow on a unit query. Stretch a worse-aligned arrow until the raw ranking reverses. Separate similarity learned by the encoder from vector length and the choice of metric.

OpenStax Calculus Volume 3 section 2.3 relates the coordinate and angle definitions and projection. CLIP Figure 3 normalises embeddings before comparison. Verify rankings, distances and the zero-vector exception in checks/dot.py.

## matmul

Which pair of rows made a score? Arrange output features as columns, then swap the right operand between a learned map and a table of candidates. Trace a cell in a three-token example. Explain why an omitted transpose can give a plausible square answer.

Dive into Deep Learning, Linear Algebra, Matrix-Matrix Products, gives the entry formula. PyTorch torch.matmul documents broadcasting of leading axes. Check the projection, scores, operation counts, transpose mistake and batched equivalence in checks/matmul.py.

## gradients

Why does a slope need a direction? Move a two-parameter prediction on a contour plot and separate local decrease from the best finite step. Test three two-dimensional moves against the exact loss, including a large overshoot.

OpenStax Calculus Volume 3 section 4.6 gives directional derivatives and steepest ascent. Dive into Deep Learning Calculus connects derivatives to the first-order approximation. Compare an explicit expansion, autograd and a central difference in checks/gradients.py.
