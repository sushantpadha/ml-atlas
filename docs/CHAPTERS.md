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

## recipe

What must be decided before anything can learn? Print one number for three timed crossings and let the choice of loss pick the mean or the median. Then fit one weight by gradient descent and watch the stride. Correct the belief that a low loss means the right goal.

Bishop section 1.1 fits the first curve, section 1.5.5 gives the conditional mean for squared loss and the median for absolute loss, and equations 1.61 and 1.62 give squared error from Gaussian noise. Dive into Deep Learning section 3.1 gives the loop. GPT-2 gives the vocabulary of 50257. checks/recipe.py verifies both minimisers, the slope, every step in the table, the stability limit and the likelihood identity.

## linear

How do we predict a number from features? Fit a line to three waits, look at the misses and show that they are perpendicular to every feature. Then remove a feature and watch another weight absorb its effect. Correct the belief that a weight measures an effect by itself.

Bishop equations 3.10 to 3.15 give the likelihood and the solution, and section 3.1.2 the projection. CS229 chapter 1 gives the cost, the LMS rule and the normal equations. checks/linear.py verifies the fit, the right angle, the gradient against autograd, the omitted feature and the variance of the slope by simulation.

## ridge

Why can two similar features get wild weights? Two surveyors measure the same routes and a change of 0.2 minutes flips the fit. Add a price on size and follow the strong and the weak direction. Correct the belief that ridge removes features or ignores units.

Bishop section 3.1.4 gives equations 3.27 and 3.28 and the name weight decay, and equations 1.65 to 1.67 the Gaussian prior. Notes on The Elements of Statistical Learning give the singular value form (3.47) and the effective degrees of freedom. checks/ridge.py verifies both days, the shares, the decay update, the limit of a tiny penalty and the prior.

## lasso

How can a fit return a short list of features? Compare the price of a tiny weight under squares and under sizes. Find the closest allowed point in a disc and in a diamond, then derive the soft threshold. Correct the belief that a zero means an unrelated feature.

Tibshirani section 2.3 gives the geometry with a rotated square and section 5 the double exponential prior. Bishop section 3.1.4 gives equation 3.29 and figure 3.4. Scaling Monosemanticity gives the modern use of the penalty. checks/lasso.py verifies the two closest points on a grid, the threshold and the optimality conditions of the iterative solver.

## logistic

How can a line predict a chance? Fit six windy evenings with a line and read 1.4 at force 8. Let the line predict log odds instead, then compare the push of the log loss with the push of the square when the model is confidently wrong. Correct the belief that squared error is fine once the sigmoid is in place.

Bishop equations 4.87 to 4.91 give the model, the derivative of the sigmoid and the gradient, and the text after them the infinite weights on separable data. CS229 chapter 2 gives the same update. checks/logistic.py verifies both fits, the table of slopes, the stable loss and the effect of a storm at force 12.

## softmax

How do several classes share one unit of belief? Score one photo against three class rows, take one gradient step by hand and watch every share move. Then replace the class rows by encoded sentences and arrive at CLIP. Correct the belief that a high share means the photo belongs to a listed class.

Bishop equations 4.104 to 4.109 give the model and the gradient. Dive into Deep Learning section 4.1 gives the derivative as softmax minus target. CLIP section 2.3 and figure 3 give the symmetric loss over a batch. checks/softmax.py verifies the step, the outer product, the invariances, mixed targets and the diagonal form of the batch loss.

## discriminative-generative

What does each kind of classifier learn? Answer one question about fog by counting and by Bayes' rule, then change the prior. Race the two kinds on simulated data with repeated clues. Correct the belief that one kind is better in general.

Bishop section 1.5.4 lists the three approaches and equations 4.57 and 4.58 the sigmoid form. Ng and Jordan give propositions 1 and 2, the logarithmic rate under extra conditions and fifteen datasets. checks/discriminative-generative.py verifies both roads and runs the race with 200 training sets per size.

## naive-bayes

Can counted words sort the mail? Weigh each word by itself and add the logarithms. Repair the zero count, then repeat one word and watch the confidence rise without new information. Correct the belief that a chance of 0.998 from this model means what it says.

CS229 sections 4.2 and 4.2.1 give the assumption and Laplace smoothing with 1 and 2 added. Bishop equations 4.81 and 4.82 give the linear score. checks/naive-bayes.py verifies every ratio, the linear form for all 16 messages and the table of copies.

## gda

How can class averages make a classifier? Draw a bell for terns and one for gulls, find the crossing and move it with the prior. Show the squares cancel. Correct the belief that a linear border needs a linear method.

Bishop equations 4.64 to 4.70 give the shared covariance case and the text after them the quadratic one. CS229 section 4.1.3 compares with logistic regression. checks/gda.py verifies the score, both borders, the vector form, the unequal spread and the effect of one outlier on a small sample.

## svm

Why prefer one separating line? Widen a channel between two groups of rocks until it touches, then add a rock in the wrong place and set a price for breaking the rule. Correct the belief that all examples shape the border and that the score is a chance.

Bishop equations 7.2 to 7.13 give the margin, the constraint form, the mixture and the dual score. Equations 7.20 and 7.21 give the soft margin. Cortes and Vapnik introduce the soft hyperplane. checks/svm.py verifies the widest channel by a search over directions, the balance of forces and the three soft solutions.

## kernels

How can a linear method separate the middle from both ends? Add the square of the wind and cut once, then find that the dot product of all pair features is the square of one dot product. Correct the belief that any similarity score is a kernel, and separate a kernel from an attention score.

Bishop equations 6.2 to 6.9 give the dual form, 6.11 and 6.12 the pair features and the text after them the test on the Gram matrix. Rahimi and Recht section 3 gives random features and their convergence. checks/kernels.py verifies the features, the series, the equality with explicit ridge, the impossible table and the error rate of random features.

## kernel-regression

How can stored examples answer a new question? Weigh three measured times by their distance to the query, derive the weighted mean from a local squared loss, then choose the width with hidden points. Rename the parts and arrive at attention. Correct the belief that a perfect fit on seen points means a good width.

Bishop section 6.3.1 gives equations 6.45 and 6.46. Dive into Deep Learning section 11.2 gives queries, keys, values and the bandwidth. checks/kernel-regression.py verifies the worked answer, the minimisation, the table of widths, the learned width, the equality with dot product scores and the evening out of distances.

## nearest-neighbours

How can we predict without fitting anything? Ask one, three and ten neighbours in one picture and get three different answers. Derive the factor of two with one line of arithmetic, then attach a neighbour table to a language model. Correct the belief that no training means no decisions.

Bishop section 2.5.2 gives the vote as K_k / K and cites the bound. Cover and Hart state R* <= R <= R*(2 - M R*/(M - 1)). Khandelwal et al. equations 2 and 3 and table 1 give 103M entries, 1024 neighbours and 18.65 to 16.12 perplexity. checks/nearest-neighbours.py verifies the votes, both error formulas by simulation, the expanded square and the unit flip.

## metric-learning

How can a model learn what close means? Search with a ferry photo and get a crane because of the light. Squeeze the brightness axis by a learned number and stop at a margin. Correct the belief that pulling matches together is enough.

Weinberger and Saul equations 1 to 3 give the linear map and M = L^T L, and equations 10 to 13 impostors, pull and push with a unit margin. Schroff et al. give the triplet loss, 128 dimensions, the margin of 0.2, semi-hard negatives and 99.63 percent on LFW. checks/metric-learning.py verifies the distances, the tie, two steps of descent, the matrix form and the collapse.

## k-means

How do we group points without labels? Anchor two buoys for six boats from a bad start and follow the cost for two rounds. Show a rectangle where nothing moves and the answer is poor. Correct the belief that a lower cost with more groups means more groups exist.

Bishop equations 9.1 to 9.4 give the cost and both steps. Arthur and Vassilvitskii give the squared distance seeding and theorem 3.1 with 8(ln k + 2). van den Oord et al. give the lookup, K = 512 and the link to k-means in appendix A.1. checks/k-means.py verifies every round, the rectangle, the falling cost and the best grouping for each number of centres.

## em

How do we fit a model when a cause was never recorded? Split four unnamed birds between two species, refit the averages and follow the shares. Explain the climb with a board under a ceiling. Correct the belief that a hard choice is needed or that a higher likelihood proves the number of groups.

Bishop section 9.2.2 gives the steps, equations 9.41 to 9.43 the limit to k-means and 9.69 to 9.72 the decomposition. Singh et al. describe generate and improve as the two steps. checks/em.py verifies every round, the identity for random shares, the maximum of the bound, the k-means limit and the frozen start.

## pca

Which one number describes two gauges best? Project four readings on every direction and find that the diagonal keeps 18 of 20. Use Pythagoras to show that most spread and least error are one goal. Correct the belief that large variation means importance and that LoRA computes components.

Bishop section 12.1.1 gives the maximum variance form and 12.1.2 the minimum error form. Hu et al. section 4.1 and equation 3 give W0 + BA with its shapes, and section 1 the width 12288. checks/pca.py verifies the eigenvalues, the constant sum, the rank r error, the linear autoencoder and the LoRA sizes.

## trees

How can nested questions predict a number? Compute the error left by each of five cuts for six crossings. Show a pattern where no first question helps although two are enough. Correct the belief that the first question is the most important cause.

Bishop section 14.4 gives greedy growth, leaf averages, pruning with a price per leaf (14.31) and the Gini index (14.33). Grinsztajn et al. give the comparison near 10000 rows and three findings in section 5. checks/trees.py verifies every cut, a small tree learner, the invariance to a logarithm and the memorising tree.

## boosting

How can weak models add up to a strong one? Fit a second stump to the misses of the first, then read the misses as a gradient on predictions. Follow the error on new data over a thousand rounds. Correct the belief that more rounds are always better.

Friedman algorithm 1 gives pseudo-responses, section 4.1 the squared error case and section 5 the learning rate. Chen and Guestrin equations 2 to 7 give the penalised objective and the leaf weight, and section 1 the Kaggle count. checks/boosting.py verifies both stumps, both gradients, the leaf weight and the simulated curves.

## generalisation

Does a good training score mean anything? Start from networks that memorise random labels. Put an error bar on a held-out score, then let a hundred guessing models compete and watch the best one shine. Correct the belief that a set you never trained on stays honest however often you use it.

Zhang et al. table 1 gives 100.0 percent training and 9.78 percent test accuracy for Inception on random labels, and 89.05 with true labels. Recht et al. give drops of 11 to 14 points on ImageNet and the preserved ranking. Dive into Deep Learning section 3.6 gives the definitions. checks/generalisation.py verifies the standard errors, the linear regression formulas and the exact expected maximum.

## bias-variance-tradeoff

Why can a more flexible model do worse? Let thousands of crews fit curves to the same floor and split their error into being wrong together and being wrong apart. Correct the belief that the split says variance must grow with the number of weights.

Bishop section 3.2 gives equations 3.41 to 3.47 and the experiment with 100 data sets. checks/bias-variance-tradeoff.py measures both parts for degrees 0 to 10 over 20000 simulated crews, checks that the parts add up to the error on new soundings and tests the effect of averaging and of more data.

## double-descent

What happens beyond a perfect fit? Simulate 40 examples with up to 1000 random features and plot both descents with and without a penalty. Correct the belief that the number of weights measures complexity, and the belief that the second valley is guaranteed.

Belkin et al. give the curve, the peak at N = n and the argument about the norm. Nakkiran et al. give the versions for width, time and data and the role of label noise. Hastie et al. theorem 1 gives the linear case and section 6 the tuned ridge. checks/double-descent.py computes the figure, the training errors, the norms and the smallest perfect fit.

## tokens

What does one row of a transformer's input describe? Cut one sentence into characters, words and pieces and count rows and scores. Then cut a four by four image into tiles. Correct the belief that a token is a word and the reshape that turns tiles into strips.

GPT-2 section 2.2 gives the case for a 256 entry byte base. Dosovitskiy et al. section 3.1 gives the patch count and patch length. checks/tokens.py verifies the counts, the patch order, the index formula and the renumbering invariance. The piece list is invented and labelled as such.

## embeddings

Why can a network not use token ids as numbers? Fit a line through two ids and read off the forced value of a third. Fetch rows of a four token table, then rewrite the fetch as a one-hot product to get the gradient. Correct the belief that an embedding holds the meaning of a word in context.

The PyTorch Embedding reference documents the lookup. Press and Wolf propose the shared input and output table and GPT equation 2 uses it. GPT-2 section 2.3 and Table 2 give the vocabulary and width. Dosovitskiy et al. equation 1 gives the patch projection. checks/embeddings.py compares the lookup, the product and the gradients.

## attention

How can one token read from the others and still have a gradient? Soften a dictionary. Score three two-dimensional keys against one query, compute the weights and blend the values. Correct the belief that a weight explains a decision and that a missing match returns nothing.

Vaswani et al. section 3.2 gives the definition with queries, keys and values. Bahdanau et al. section 3.1 gives the weighted sum of annotations and the abstract names the fixed-length bottleneck. Dive into Deep Learning equations 10.1.1 to 10.1.5 give the Nadaraya-Watson reading. checks/attention.py verifies the row, the Gaussian kernel identity for unit keys and the permutation and shift invariances. Leave the divisor to the scaling chapter.

## heads

What can two heads return that one cannot? Give two tokens two features and ask for one feature from each. Draw the segment one head can reach and the box two heads can reach. Correct the belief that heads cost extra parameters or receive assigned roles.

Vaswani et al. section 3.2.2 gives the projections, the eight heads of width 64 and the cost argument. Michel et al. tables 2 and 3 report test-time head removal. checks/heads.py verifies the reachable points, the parameter count, the strip decomposition and the reshape mistake. A0 is a starter task, so the chapter and script stop short of a full layer.

## masks

How can one training pass give an honest prediction at every position? Compare three ways to hide a third score and raise that score to expose the leak through the denominator. Draw the triangle and one padded column. Correct the belief that zero hides a score and that True always means the same thing.

Vaswani et al. section 3.2.3 describes setting illegal connections to minus infinity. The PyTorch references for scaled_dot_product_attention and MultiheadAttention document opposite boolean conventions. checks/masks.py verifies the table, the zero gradient, the combined mask, both conventions and the empty row.

## positions

Why can plain attention not tell a biter from the bitten? Run the same three embeddings in two orders and get the same row. Add a position table, then compute one from sines and cosines. Plot dot products from two fixed positions to show that the curve moves without changing shape. Correct the belief that a causal model and an encoder are equally blind to order.

Vaswani et al. section 3.5 gives the wave table and the fixed linear map between offsets. GPT section 4.1 and Dosovitskiy et al. section 3.1 use learned tables. checks/positions.py verifies the swap, the offset identity, the rotation matrix, the causal exception and the plotted paths.

## transformer-mlp

What does a token do with what attention brought it? Ask for a feature that fires on exactly one of two flags, fit a straight line and watch it fail, then solve it with two clipped units. Read hidden units as keys and values. Correct the belief that this layer is a small finishing step.

Vaswani et al. section 3.3 gives the equation, the sizes 512 and 2048 and the kernel size one remark. Geva et al. section 2 gives the key and value form and the two thirds count. Hendrycks and Gimpel define GELU. checks/transformer-mlp.py verifies the table, the line fit, the sum over units, token independence and the operation counts.

## block

Where does the norm go, and why does it matter? Follow one four-feature row through two stops of a pre-LN block, then redo the first stop with the norm on the stream. Estimate how much of the first row survives twenty-four stops. Correct the belief that the residual path only helps gradients.

Vaswani et al. section 3.1 gives the post-LN form. GPT-2 section 2.3 moves the norm, adds a final norm and scales residual weights by one over the square root of the residual layer count. Xiong et al. compare gradients at initialisation. Table 1 of the ViT paper and Table 2.1 of the GPT-3 paper give sizes for the estimate. checks/block.py verifies the trace, the fade, the zeroed identity test and the counts. A0 asks for this block, so the runnable sample uses PyTorch's layer.

## vit

What has to change before a transformer can classify an image? Feed patches as tokens and add one learned row that reads them. Follow the shapes of ViT-Base and count its weights exactly. Correct the belief that a Vision Transformer has no locality at all.

Dosovitskiy et al. section 3.1 gives equations 1 to 4 and the inductive bias remark, Table 1 gives sizes, section 3.2 gives position interpolation and section 1 gives the data scale claim. CLIP section 2.4 gives the extra layer norm. checks/vit.py verifies the size, the readout example, the shuffle tests and the resized grid. A0 is protected, so the sample counts weights and builds no model.

## bert

How can a model use the words on both sides of a target without copying it? Replace fifteen percent of the tokens and grade only those. Count the groups for a full sequence and compute a two position loss with the right and wrong denominators. Correct the belief that BERT is GPT read in both directions.

Devlin et al. section 3 gives the summed inputs and the CLS token. Section 3.1 gives the 15, 80, 10 and 10 percent rule and the next sentence task. checks/bert.py verifies the counts, losses, shares and size estimate.

## gpt

How can one small question train a model that writes anything? Split the probability of a sentence into next token guesses, line up inputs and shifted targets, and grade three guesses by hand. Correct the belief that the model stores a finished answer before writing.

GPT section 3.1 equations 1 and 2 give the objective and the shared output table. GPT-2 section 2.3 and Table 2 give sizes, and its repository notes that the printed counts were wrong. GPT-3 section 2 defines the few-shot settings and Table 2.1 gives the largest size. checks/gpt.py verifies the losses, the gradient, the prefix equivalence and the parameter count.

## tokenisers

What must a tokeniser promise, and how does it choose between cuts? Show a round trip that loses a space. Compare three cuts of one word under invented piece probabilities and a greedy rule that picks the worst. Correct the belief that a tokeniser can be swapped freely.

Kudo and Richardson define lossless tokenisation as decoding to the normalised text and treat spaces as a symbol. Kudo gives the product of piece probabilities and the Viterbi search. GPT-2 section 2.2 argues for bytes and CLIP section 2.4 lowercases its text. checks/tokenisers.py runs the search, the greedy rule and the counts.

## bpe

How can a list of pieces come from data? Merge the most frequent neighbouring pair in a four word corpus, four times, and cut an unseen word by replaying the merges. Correct the belief that BPE picks the longest match or finds meaningful parts.

Sennrich et al. section 3.2 gives the algorithm, the end of word symbol and the size rule. Their Figure 1 uses the words low, lowest, newer and wider without counts. Our counts and tie rule are our own. GPT-2 section 2.2 gives the byte version. checks/bpe.py runs the merges and the encoder.

## decoding

Does the most probable token at each step give the most probable text? Multiply along a two step tree and find the better path through the less likely token. Show why raw scores prefer short answers. Correct the belief that decoding should always look for the most probable text.

Wu et al. describe beam search, the bias towards short results and the length penalty. Holtzman et al. section 4.3 compares the per-token probability of human text with beam search output. checks/decoding.py verifies the tree, the beam widths, the length example and the count of repeated positions.

## decoder-sampling

How do you get variety without drawing nonsense from the tail? Add up a tail of tiny probabilities over fifty steps. Apply temperature, top-k and top-p to five tokens and compare the rows. Correct the belief that temperature removes unlikely tokens or adds knowledge.

Holtzman et al. define the nucleus, the renormalisation and the temperature and criticise a constant k. Fan et al. section 5.4 sample from ten candidates. The min-p paper defines a threshold relative to the largest probability. checks/decoder-sampling.py verifies the table, the power form, the order of operations and the tail estimate.

## rope

How can a score depend on the distance between tokens for any content? Rotate queries and keys by their positions and move the pair to show that the angle stays. Prove it from two facts about rotations. Correct the beliefs that RoPE handles any length and that it forces a preference for near tokens.

Su et al. section 3.2 equations 11 to 16 state the goal and the solution, equation 34 the direct computation, section 3.4.3 the decay. This is a sensitive derivation. checks/rope.py verifies the shift invariance, norms, block matrices, the cosine form through complex numbers, the previous token head and the equivalence of two pairings.

## rmsnorm

Which half of layer norm does the work? Normalise one row, a scaled copy and a shifted copy with both methods. Correct the belief that RMSNorm shrinks the model in a noticeable way.

Zhang and Sennrich section 4 gives the equation, the scale invariance and the hypothesis. Their abstract gives the running time range of 7 to 64 percent. LLaMA section 2.2 uses RMSNorm before each part. checks/rmsnorm.py verifies the table, the fixed length and the agreement on centred rows.

## swiglu

What does a hidden unit gain from a separate gate? Multiply three contents by three gates and watch the loudest unit go silent. Count three matrices against two. Correct the beliefs that a gate lies between zero and one and that the gain has a known cause.

Shazeer section 2 gives FFN_SwiGLU, the two thirds rule and the variants. Table 1 gives log perplexities of 1.677 for ReLU, 1.648 for the bilinear layer and 1.636 for SwiGLU at 524288 steps. LLaMA section 2.2 and Mistral Table 1 give hidden widths. checks/swiglu.py verifies the table, the counts and the effect of swapping roles.

## mqa

Why is writing text slow when each step does so little arithmetic? Size the cache of an example model, then share one key and value head among all query heads. Two queries against one key table show that heads can still differ. Correct the belief that sharing reduces the number of scores.

Shazeer section 2.4 derives the ratio n/d + 1/b for standard attention and section 3.1 the shared version. Sections 4.2 and 4.3 report quality and cost per token. checks/mqa.py verifies the cache sizes, both ratios and the broadcast equivalence.

## gqa

How can a model keep most of the variety of many key heads at a fraction of the cache? Draw four query heads with four, two and one key and value heads. Average the heads of a trained model and show how two opposite keys cancel. Correct the wrong repeat order and the belief that fewer groups mean fewer scores.

Ainslie et al. define G groups with the two extremes, compare mean pooling with other conversions, use 5 percent extra training and select eight groups. Mistral 7B Table 1 gives 32 heads and 8 key and value heads. checks/gqa.py verifies the cache, the grouping, both repeat orders and the averaging identity.

## mla

Can the cache hold a summary and still give every head its own keys? Compare four cache sizes for the DeepSeek-V2 shape. Regroup one product to move the rebuild onto the query, then show what a rotation per position does to it. Correct the belief that this compresses a finished model's cache.

DeepSeek-V2 section 2.1 equations 9 to 17 give the compression and the decoupled rotary key. Table 1 gives the cache formulas. Section 3.1.2 gives 5120 features, 128 heads, a 512 latent, a 64 feature rotary key and 60 layers. This is a sensitive derivation. checks/mla.py verifies the counts, the regrouping, the rank bound and the failure under rotation.

## sliding-window

How can the cost of a new token stay flat as a text grows? Mask all but the last three tokens on an eight token square, then follow what token seven can receive through three layers. Store keys in a ring. Correct the belief that a long theoretical reach means reliable recall.

Mistral 7B section 2 gives the 4096 token window, the reach of W times k tokens, the 131K figure and the position i mod W. Longformer section 3.1 gives the linear cost. checks/sliding-window.py verifies the pair count, the reach by boolean products, the ring cache against the masked square and the filled cells of the figure.

## sparse-attention

Can a cheap pattern connect any two tokens in two steps? Combine a window of four with a stride of four on sixteen tokens and route a message from 2 to 13. Prove that the route always exists and choose the stride that minimises the links. Correct the belief that skipped pairs are free speed.

Child et al. section 4.2 states the path requirement and section 4.3 the strided and fixed sets. Their abstract gives the N root N cost. Longformer section 3.1 gives global tokens. BigBird section 2 gives the three kinds of link and section 3.4 the limitation. Native sparse attention gives learned block selection. checks/sparse-attention.py verifies connectivity for several sizes, the figure's cells and the best stride.

## linear-attention

When can you sum over keys before you know the query? Compute one blend in both orders with two features and three keys, then add a fourth key to the running store. Correct the belief that linear attention is a faster way to compute softmax attention.

Katharopoulos et al. equations 3 to 5 give the regrouping, equation 7 the elu feature map, equations 8 to 12 the causal sums and 16 to 20 the recurrent form. Section 3.2 states that the exponential kernel has infinite dimensional features. This is a sensitive derivation. checks/linear-attention.py verifies both orders, the causal recurrence, the rank bound, the sharpness example and the cost ratio.

## state-space-models

Can a model carry the past in a fixed state and still train in parallel? Follow one leaky state through four inputs and get the same answer from a convolution. Let the token set the leak and merge two steps into one. Correct the belief that flat cost means unlimited memory.

Gu, Goel and Re section 2 gives the continuous model, the discrete recurrence and the kernel. Gu and Dao make the step and the input and output weights depend on the token, note that this loses the convolution and use a parallel scan. Their Theorem 1 gives the gated form. checks/state-space-models.py verifies both forms, the zero-order hold formula, the tree of merges and the half-life.

## hybrids

Do all layers need the same kind of memory? Estimate the cache of three layer mixes at 256K tokens and compare it with the published table. Correct the belief that a hybrid has linear cost.

The Jamba paper gives the 1 to 7 ratio, the cache table, the ablation scores on a prompted sentiment task (48.8, 84.1 and 90.9) and the result on positions. The Nemotron-H report gives 4 attention, 24 Mamba-2 and 24 MLP layers for its 8B model. checks/hybrids.py computes the three caches from the shapes of the compared models.

## moe

Can a model own many weights and use few of them per token? Route one token to two of four experts, then rebuild the 47 and 13 billion figures of Mixtral from its layer sizes. Show how a popular expert grows more popular. Correct the beliefs that experts match topics and that a sparse model needs little memory.

Mixtral section 2 gives the top two softmax, Table 1 the sizes and section 5 the routing analysis. Switch Transformer equations 3 to 6 give capacity and the balancing loss with alpha 0.01. Shazeer et al. describe the collapse towards a few experts. DeepSeekMoE gives small and shared experts and 2.8 of 16.4 billion active weights. checks/moe.py verifies the routing, both totals, the balance example, its gradient and grouped execution.

## pretraining-data

What do you do to the web before a model can learn from it? Follow the token count through the FineWeb filters, then derive why the smallest random hash measures overlap. Two ferry sentences give an overlap of 0.6. Correct the belief that more duplicate removal is always better.

FineWeb section 3 gives the stages, the 14 by 8 hash setting and the failed global version, and section 4 the classifier. Lee et al. give the copied sentence and the memorisation rates. Villalobos et al. version 2 (June 2024) gives the stock estimate. checks/pretraining-data.py verifies the overlap, simulates the hash, computes the curve and checks the token totals.

## kaplan-scaling

Can cheap models predict an expensive one? Draw the published size law, then ask what ten times more of each resource buys. Count six operations per weight and token and check GPT-3. Correct the beliefs that the line continues forever and that it is a law of intelligence.

Kaplan et al. section 1.2 gives exponents 0.076, 0.095 and 0.050 and the constant 8.8e13. Section 2.1 gives C = 6 N per token, table 6 the split 0.73 and 0.27, section 3 the range of 768 to 1.5 billion parameters. checks/kaplan-scaling.py verifies the factors, the predictions, the GPT-3 estimate and the figure.

## chinchilla

Same compute, two models. Which wins? Compare Gopher with Chinchilla, then plot the loss along a fixed budget and derive the condition at the bottom. Correct the belief that twenty tokens per weight is a constant of nature.

Hoffmann et al. give the sizes, tokens, MMLU scores, table 2 exponents and equation 10. Besiroglu et al. give the refit with E 1.8172, A 482.01, a 0.3478, B 2085.43 and b 0.3658, and the reason for the mismatch. Llama 3 gives 402 billion weights at 16.55 trillion tokens. checks/chinchilla.py verifies the optimum by formula and grid, the even split and the figure.

## scaling-after-chinchilla

Which model is cheapest over its whole life? Compare two models with equal predicted loss and find where serving pays back the longer training. Then ask how often a corpus can be read again. Correct the belief that a model far from twenty tokens per weight was trained by mistake.

Sardana et al. equations 2 and 3 give the objective, and section 2 the example of 13.6 billion weights on 2.84 times the data with a 28 percent saving. Muennighoff et al. give the effective data formula with 15.39. Llama 3 gives the statement on longer training of small models. checks/scaling-after-chinchilla.py reproduces the equal loss, the crossing, the 28 percent and the value of repeats.

## emergence

Did the model change suddenly or did the grade? Give one smooth model two graders and see a flat line shoot up. Show that a small test hides small abilities. Correct both extremes, that skills appear by magic and that emergence is nothing.

Wei et al. give the definition, the arithmetic example at 13 billion weights and their own caution about exact match. Schaeffer et al. give the p to the L model, the 92 percent figure, the rescored arithmetic and the vision tests. checks/emergence.py verifies the table of powers, the invented curves, the log derivative and the chance of an empty score.

## training-compute

How much work is a training run? Estimate GPT-3 twice, by weights and tokens and by chips and days. Then get the achieved share of peak for Llama 3.1 405B and count AlexNet layer by layer. Correct the beliefs that a compute figure is a measurement and that it includes all the work of a project.

Published: Patterson et al. table 4 for GPT-3 and T5, Llama 3 paper and card, AlexNet paper, NVIDIA's H100 page. Estimates: Epoch AI for GPT-4 (2e25, May 2024) and for growth rates (May 2024 and 5 November 2026). checks/training-compute.py verifies both routes, the AlexNet count, the doubling time and the dots.

## flops-dollar

What does one dollar compute, and who pays for growth? Convert the DeepSeek-V3 bill to operations per dollar. Divide two growth rates and compare with a third. Correct the belief that better chips explain most of the growth in compute, and separate three meanings of cost.

Published: DeepSeek-V3 table 1 (December 2024). Estimates: Epoch AI trends page of 5 November 2026 (1.49, 5 and 3.5 times per year with intervals), Cottier et al. 2024 (40 million dollars for GPT-4, shares of cost), Epoch AI 2023 (8 times from 16-bit matrix units). checks/flops-dollar.py verifies the bill, the rate and the growth arithmetic.

## power

What does a training run draw from the grid? Compute the energy of GPT-3 and compare with homes. Then compare energy per operation between two runs. Correct the confusion of power with energy and of a chip's rating with a site's draw.

Published: Patterson et al. table 4 and section 2.5 for GPT-3, the Llama 3.1 card for GPU hours and rated watts, NVIDIA for server power, EIA for homes (2022 data). Estimates: Epoch AI and EPRI (August 2025) for growth of 2.2 times per year and the 2030 projection, Cottier et al. for the share of energy in cost. checks/power.py verifies the products.

## algorithmic-progress

Can the same result get cheaper without better chips? Retrain to AlexNet's accuracy with 2019 methods, then define effective compute as a shift of the loss curve. Correct the belief that progress is one number and that it can be separated cleanly from scale.

Hernandez and Brown give 44 times between 2012 and 2019, 11 times for hardware and 61 times for translation. Ho et al. give 8 months with a 95 percent interval of 5 to 14 and the split between scale and algorithms. Both are studies by outsiders to most of the models they use. checks/algorithmic-progress.py verifies the rates, the product with compute growth and the shifted curves.

## compute-milestones

How do you link a compute jump to a result? List four systems with the origin of each number. Split the jump from AlexNet to GPT-3 into three factors, then sort pairs of models by how clean the comparison is. Correct the belief that a new result proves that its scale was necessary.

Published: AlexNet paper for hardware, days and error, Patterson et al. for GPT-3's hardware and total, GPT-3 paper for the arithmetic of two sizes, Hoffmann et al. for Chinchilla and Gopher, the GPT-4 report for MMLU and for what it withholds. Estimates: AlexNet and Chinchilla compute are our counts, GPT-4 compute is Epoch AI's from May 2024. checks/compute-milestones.py verifies the factors and shares.

## sft

Why does a model that knows the answer not give it? Show one conversation with a loss mask and grade three tokens. Then ask how little data is enough. Correct the beliefs that fine-tuning is a good way to add facts and that a rising validation loss means worse answers.

InstructGPT gives 13 thousand training prompts, the compute of each stage and the remark on overfitting. LIMA gives 1000 examples, 43 percent and the hypothesis. Gekhman et al. give the effect of unknown facts. checks/sft.py verifies the masked cost, the missing gradient at masked positions, the learning of prompt embeddings through attention, the fitted frequencies and the share of compute.

## reward-models

How do you turn "A is better than B" into a number? Convert score gaps to win probabilities, derive the push on each score and look at what the data cannot tell you. Correct the beliefs that a score has an absolute meaning and that the model learns quality itself.

InstructGPT section 3 gives the pairwise loss, 33 thousand prompts, rankings of 4 to 9 answers, the bias shift and 72.6 percent agreement. Singhal et al. give the share of reward explained by length. checks/reward-models.py verifies the table, the gradient, the shift, the pair counts, the gap for 72.6 percent agreement and the behaviour on a cycle.

## policy-gradients

How do you improve a model when the reward has no derivative? Work with three possible answers so that the exact gradient and every sample can be written down. Add ten to all rewards and watch the samples go wild while the average stays put. Correct the beliefs that the loss value is meaningful and that a failed sample teaches nothing.

This is a sensitive derivation. checks/policy-gradients.py compares the exact gradient with 20000 samples, enumerates the updates and variances of the table with and without a baseline, checks the identity on 20 random cases against autograd, and compares the sum over tokens with autograd on all nine two-token responses. PPO equation 1 and Ahmadian et al. give the estimator and the baseline.

## ppo

Can you take many steps on samples from an old model? Repeat an update on one sample until the model bets everything on it, then add the ratio and the band. Draw the clipped objective for a good and a bad sample. Correct the beliefs that the clip guarantees a small change and that it is always essential for language models.

Schulman et al. equations 1, 6, 7, 9, 11 and 12 give the estimator, the objective, the critic loss and the advantages, and table 1 the comparison (-0.39 against 0.82). Ahmadian et al. report fewer than 5 percent clipped terms. checks/ppo.py verifies the six example values, the slopes, the equality with the policy gradient at the old model, the runaway experiment, the advantage sum and the figure.

## rlhf

What goes wrong when you optimise a learned judge? Chain the three stages, show the turn of the true score and solve the penalised problem for three answers at four prices. Correct the beliefs that a rising reward means a better model and that the penalty cures overoptimisation.

InstructGPT gives the pipeline, the 1.3 billion against 175 billion result, 85 percent and the compute. Gao et al. give the functional form for best-of-n, the gold reward setup and the effect of the penalty. The DPO paper gives the closed form. checks/rlhf.py verifies the table, compares the closed form with gradient ascent, checks that the optimum equals beta log Z and computes the figure.

## dpo

Can comparisons train a policy directly? Recover three scores from two sets of probabilities, then insert that hidden reward into the comparison loss. Show two states with equal loss, one good and one bad. Correct the belief that DPO always makes the preferred answer more likely.

This is a sensitive derivation. Rafailov et al. give the closed form, the cancelled normaliser, equation 7, the gradient and the summarisation win rates of 61 and 57 percent. Razin et al. give the fall in refusals from 74.4 to 33.4 percent. checks/dpo.py recovers the reward, checks the gradient against autograd, verifies the table and shows that DPO with ideal comparisons converges to the closed form.

## constitutional

Can a page of principles replace thousands of verdicts? Follow a draft through critique and revision, then a pair through a judge. Derive the score gap that a soft label asks for and explain the clamp. Correct the belief that AI feedback removes human choices.

Bai et al. give the two stages, 16 principles, soft labels, the clamp to 40 to 60 percent after reasoning, less evasive answers and the overtrained boilerplate. checks/constitutional.py verifies the normalised label, the gaps, the fit by gradient descent and the gradient.

## chain-of-thought

Why does writing the steps change the answer? Compare a blurted product with one on paper, then read the table for four models. Count sequential layers and the decay of a chain. Correct the belief that the written steps reveal the cause of the answer.

Wei et al. table of GSM8K results gives the eight percentages, the eight examples and the tests with dots and with the working after the answer (on LaMDA 137B: 6.5 percent base, 14.3 with working, 6.4 dots, 6.1 after the answer). Turpin et al. give the bias toward option A and the 36 percent. checks/chain-of-thought.py verifies the arithmetic, the sum over chains, the layer count and the decay.

## self-consistency

When do many samples beat one? Compute the exact chance that a vote is right for a question where the right answer leads and one where a mistake leads. Correct the belief that more samples always make the answer better.

Wang et al. give 56.5 to 74.4 percent with 40 samples, the comparison with weighted votes, the effect of agreement and the remark on 5 to 10 samples. Brown et al. give coverage of 98.44 percent against 41.41 percent for voting on MATH with 10000 samples. checks/self-consistency.py enumerates all vote counts, confirms one value by simulation and computes the figure.

## verifiers

What changes if you can recognise a right answer? Compare coverage with picking by a judge that is fooled once in a thousand samples, and find the turn. Use Bayes' rule for the value of an accepted answer. Correct the belief that more samples always help once you have a verifier.

Cobbe et al. give 100 samples, the comparison of 6 with 175 billion weights, the factor of about 30 and the decline after 400. checks/verifiers.py verifies the coverage, the accepted shares, the invented trap model by formula and by simulation, and the figure.

## process-rewards

What do you miss by checking only the answer? Show a lucky solution, then a chart of five step scores. Multiply them, compare product with minimum and ask who labels the steps. Correct the belief that step labels made from rollouts measure correctness.

Lightman et al. give 800 thousand labels over 75 thousand solutions, 78.2, 72.4 and 69.6 percent with best of 1860 and the product rule. Math-Shepherd gives the labels from 8 completions. DeepSeek-R1 gives the reason for avoiding learned rewards. checks/process-rewards.py verifies the products, the example equation and the rollout labels.

## search

How can a model recover from a bad first step? Play the game of 24 with four numbers, draw three first moves and prove two of them dead. Compare one chain, ten chains and ten tries per step. Correct the belief that branching itself brings the gain.

Yao et al. give 4 percent for one chain, 74 percent for search with five kept states and the roles of proposer and judge. Snell et al. give the comparison of beam search and best-of-n by budget and difficulty. checks/search.py enumerates all moves of the puzzle, counts 36 first states of which 7 can win, and verifies the success rates with a perfect and an imperfect judge.

## rlvr

What can you train on when a program can check the answer? Replace the reward model by a check, then compute which problems produce mixed groups of 4 and 16 samples. Show a function that passes the visible tests and fails a hidden one. Correct the belief that a program cannot be gamed.

Tulu 3 gives the name, the datasets and the gain from 59.9 to 67.3 percent on MATH for the 405 billion model. Baker et al. give the hacks, 95 against 60 percent recall and the hidden cheating. DeepSeek-R1 supports the choice of exact checks. checks/rlvr.py verifies the mixed-group formula by simulation, the zero advantages, the example with visible and hidden tests, and the figure.

## grpo

Can a model be its own yardstick? Work through four tries at one problem, then ask whether the group mean is a legal baseline and prove that it only shortens the step. Show how the division by length favours long wrong answers. Correct the beliefs that GRPO says which answer is good and that longer answers always mean deeper reasoning.

This is a sensitive derivation. DeepSeekMath gives equations 3 and 4, 64 samples, the penalty weight 0.04 and the gains. DeepSeek-R1 gives 16 samples and a weight of 0.001. Liu et al. give the two biases and the corrected form. checks/grpo.py compares the loss gradient from autograd with the hand formula, computes the table, enumerates all 27 groups of three draws against the exact gradient, and checks that the drift term averages to the KL divergence.

## test-time-compute

What can you buy after training stops? Plot coverage for three kinds of question and their average, then split a budget of twenty. Compare a small thinking model with one fourteen times larger, including traffic. Correct the belief that test-time compute and training compute are interchangeable.

Snell et al. give the dependence on difficulty, the factor of about four, the comparison with a 14 times larger model and the role of inference load. Brown et al. give coverage curves. checks/test-time-compute.py verifies the coverage values, finds the best split by trying all, the equal-work comparison and the traffic at which the larger model becomes cheaper.

## o1-generation

What changed in September 2024, and how much do we know? Read OpenAI's four AIME numbers as training, vote and selection. List what was stated and what was not. Correct the belief that popular explanations of o1 are facts.

Published on 12 September 2024 by OpenAI: 12, 74, 83 and 93 percent on AIME 2024, reinforcement learning on chains of thought, improvement with train-time and test-time compute, hidden reasoning. Published on 20 December 2024 by the ARC Prize, with later updates: 75.7 and 87.5 percent for o3 preview with 6 and 1024 samples and token counts. Everything about architecture or search is inference. checks/o1-generation.py verifies the percentages from the exam scores and the ratios of the two ARC runs.

## r1-generation

What does an open report let you learn? Follow R1-Zero from 15.6 to 77.9 percent with rewards from rules, then the four stages of R1 and the bill. List what others did with it. Correct the beliefs that the quoted cost covers the whole model and that R1 disproves process rewards.

Published by DeepSeek (January 2025, version 2 of January 2026): the two rewards, 16 samples, AIME scores, stages, 147 thousand GPU hours and 294 thousand dollars at an assumed price, 800 thousand distillation samples. Published by the s1 authors (January 2025): 1000 examples, 26.7, 50.0 and 56.7 percent and 7 GPU hours. Comparisons with o1 are DeepSeek's own tests. checks/r1-generation.py verifies the hours, the shares and a toy version of the reward.

## reasoning-after-r1

How do you compare models that think for different lengths? Tabulate three open reports by date, setting and training, then divide tokens by solved questions for two invented models. Correct the habit of ranking models by one score. Tier short, one equation and one table.

All system facts are published by the labs: Qwen3 (14 May 2025) for modes and budget, GLM-5 (24 February 2026) for per-turn thinking, groups of 32 and 30.5 against 50.4 on Humanity's Last Exam, Kimi K3 (version 2 of 7 August 2026) for effort levels, budgets and nine experts. Raschka (18 July 2026) is an outside overview. checks/reasoning-after-r1.py verifies the ratio and the budgeted reward.

## kv-cache

Why does generating 500 tokens not cost 500 full passes? Count token passes with and without a cache, then show the triangle of scores with one new row. Correct the beliefs that the cache is an approximation and that any edit can reuse it.

Pope et al. describe the cache and its costs. The vLLM paper supports its importance on servers. Mistral 7B table 1 gives the shape for the size estimate. checks/kv-cache.py verifies the counts, the size, the equality of cached and full attention step by step, and which cached rows change after an edit with and without a causal mask.

## prefill-decode

Why does a chip read a thousand tokens faster than it writes five? Estimate compute time and read time for one pass in both phases, find the token count where they meet and add users to the decode. Correct the belief that more FLOPs make generation faster.

Pope et al. analyse the phases. Patel et al. give the medians of 1500 and 13 tokens for coding and 1020 and 129 for conversation and the effect of power caps. NVIDIA's page gives the rated speeds. checks/prefill-decode.py computes all times, the crossing at 295 tokens and the table.

## continuous-batching

How do you keep a batch full when answers end at different times? Schedule four requests on two slots with both methods and count idle slots. Then let a long prompt arrive. Correct the belief that better batching makes a single user faster.

Orca gives iteration-level scheduling, selective batching and 36.9 times the throughput of FasterTransformer at equal latency. Sarathi-Serve gives chunked prefills and up to 2.6 times the capacity for Mistral 7B against vLLM. checks/continuous-batching.py simulates both schedules, checks finish times, the share of slots in use and the stall estimate.

## paged-attention

How do you store something that grows by an unknown amount? Compare a reservation of 2048 tokens with blocks of 16 for a conversation of 300. Show two answers that share a prompt. Correct the beliefs that paging changes the attention result and that it shrinks the cache of one long text.

Kwon et al. give 20.4 to 38.2 percent of useful memory, the default block of 16 tokens, copy on write, preemption by swapping or recomputing and 2 to 4 times the throughput. checks/paged-attention.py verifies the counts, the capacity of 8 GiB, a small pool with reference counts and copy on write, the sharing example and the average waste.

## speculative-decoding

Can a weak model speed up a strong one without changing its text? Work one position with three tokens, showing the overlap, the excess and the missing mass. Then price drafts of different lengths. Correct the beliefs that the output becomes a mixture and that the trick always pays.

This derivation is checked with exact fractions. Leviathan et al. give the acceptance rule, the replacement distribution, the expected number of tokens, acceptance rates in table 3 and speedups of 2 to 3 times. checks/speculative-decoding.py verifies the example, the identity on 200 random pairs of distributions, the expected tokens by simulation, the speed estimates and the best draft length.

## long-context

Treat length as three separate problems, namely cost, positions and recall. Derive the length at which attention costs as much as the weights. Show the dip in the middle with published numbers. Correct the beliefs that the KV cache makes long prompts cheap and that finding one hidden sentence proves long-range reasoning.

Chen et al. give the rescaled position and about 1000 steps from 2048 to 32768. Liu et al. give the accuracies for 20 documents. RULER gives claimed and effective lengths from 2024. DeepSeek reports the savings of V4 in April 2026. checks/long-context.py verifies the memory, the crossover, the shares of work, the rescaled angles and the plotted curve.

## agents-tools

Where does the action happen if a model only writes text? Draw the loop, compare thinking with acting, and then multiply twenty steps. Correct the beliefs that an agent is a different kind of model, that tools remove errors, and that careful instructions stop injected ones.

ReAct gives the results on HotpotQA, FEVER and ALFWorld. METR gives the time horizons, the doubling time of 207 days with its interval and the limits of its tasks. Greshake et al. define indirect prompt injection. checks/agents-tools.py verifies the success rates with and without retries, the tokens read, the consistency of METR's end points with its doubling time, and a minimal loop with a calculator.

## evaluation

Open with one model and two MMLU scores. Score three invented questions by three rules, then ask whether a lead on 30 problems is luck. Correct the beliefs that a multiple choice score is unambiguous and that a leaderboard gap is a fact about the models.

The Hugging Face note gives 0.637, 0.488 and 0.636 for LLaMA 65B under three programs and describes their rules. Miller gives the standard errors, clustering and the paired test. Zheng et al. give the agreement with people and the position bias. checks/evaluation.py verifies the three rules on invented scores, the errors, the paired example and the winner among ten equal models.

## contamination

The exam lies on the web and the crawler reads it. Compute the reported score for a leak of 30 percent, then show what a ten-word overlap search finds and misses. Correct the beliefs that contamination requires cheating, that filters solve it, and that all progress is contamination.

GSM1k gives drops of up to 8 points and small ones for leading models. Yang et al. give about 86 percent on MMLU after training on rewordings. LiveCodeBench gives the drop after a release date. The GPT-4 report states the use of GSM8K data. checks/contamination.py verifies the mixture, a second mixture with the same score, and the overlap search on three made-up texts.

## interpretability

You can print every number and still have no explanation. Split the question into present and used. Probe a toy network that carries a colour it ignores, then swap values. Correct the beliefs that a good probe proves use, that one neuron is one concept, and that a named feature is a finished finding.

Hewitt and Liang give the control task and the accuracies. Meng et al. give the three runs and the site in middle layers. The Anthropic report from May 2024 gives the size, the variance explained, the bridge and the limits. checks/interpretability.py builds the toy network, trains both probes, swaps and patches values, and verifies the overlaps of three features in two dimensions.

## frontier-today

One page, one table and one equation, dated 29 December 2026. Show who publishes sizes and who does not. Estimate pretraining work for two open models. Correct the beliefs that one leaderboard settles the question and that precise rumours are facts.

Published claims come from the launch page of GPT-6.3 Astra, the system card of Claude Fable 5.2, the model card of Gemini 4 Carbon and the reports on Kimi K3, DeepSeek-V4 and GLM-5. Epoch AI is the outside source. checks/frontier-today.py computes both estimates and the active shares.

## representation

Which differences should two views preserve? Compare the same four items grouped by colour or by shape, then test which labels a frozen encoder makes linearly accessible.

SimCLR Figure 8 and Table 3 compare the layers before and after projection. checks/representation.py verifies the distance identity and the limit of a linear probe on XOR.

## triplet

How narrow can a correct match be? Compare two correctly ranked triplets and show why only one gives a gradient.

FaceNet gives the margin and semi-hard mining rule. checks/triplet.py verifies the losses, gradients and breakpoints.

## infonce

Which candidate came with the query? Work a three-way example and derive why the optimal score discounts frequent candidates.

CPC gives the sampling rule and MoCo the dot-product score. checks/infonce.py enumerates the posterior.

## temperature

Why do identical rankings give different gradients? Keep the scores fixed and change the target as the temperature falls.

SimCLR Table 5 compares pairing and probe accuracy. CLIP section 2.5 describes the learned scale. checks/temperature.py verifies both gradient limits.

## simclr

Can a model match crops by colour alone? Read the augmentation ablation, then trace the six candidate lists for three images.

SimCLR Figures 5, 6 and 8 and Table 1 give the evidence. checks/simclr.py verifies the six losses and the single-image case.

## moco

How can a small batch supply many negatives? Follow two queue updates and derive the weights of past encoders.

MoCo sections 3.1 to 3.3 and Figure 3 give the update order and queue comparison. checks/moco.py verifies the average, ages and storage cost and runs two updates.

## clip

How can two encoders score every pair? Derive the symmetric loss and follow one logit through both normalisations.

CLIP sections 2.3 to 2.5 give the architecture and training setup. checks/clip.py verifies the gradients and comparison cost.

## zero-shot

How does a prompt become a classifier weight? Change one description, then add a competing class.

CLIP section 3.1 describes prompt ensembles. checks/zero-shot.py verifies the linear classifier and the change in probabilities.

## metrics

When several captions fit, which queries count as hits? Reverse a rectangular gallery and recompute recall.

SCAN Table 2 compares gallery sizes. checks/metrics.py verifies both directions and the random baseline.

## noise

How does a valid but unmarked caption affect training? Compare three gradients for one row.

CLIP describes web collection and Chuang et al. model class collisions. checks/noise.py verifies the gradients and collision probabilities.

## siglip

Can each pair contribute separately? Derive the constant bias and trace two devices exchanging text embeddings.

SigLIP sections 3.2 and 3.3 give the computation and Table 4 tests initialisation. checks/siglip.py compares full and chunked losses.

## vlm

How does a decoder use patch features to write an answer? Separate the attention mask from the positions that contribute to the loss.

LLaVA sections 4 and 5 describe the connector and training stages. checks/vlm.py verifies the label shift and connector gradient.

## paper

Which comparison supports each design choice? Separate the effects of the loss, starting weights and schedule, and identify the missing controls.

TinyCLIP Tables 1 to 4 and 6 and supplement Figure 7 give the measurements. checks/paper.py computes the differences and draws the panels.

## a0

Where does the first head disagree with the reference? Check the per-head weights before testing either residual branch.

PyTorch 2.9 specifies the reference interface and ViT equations 2 and 3 give the branch order. checks/a0.py tests the fixtures and shows how averaging hides a head swap.

## a1

Can plausible accuracy conceal a class-order error? Test label order, preprocessing and batching separately.

The OpenCLIP README and torchvision CIFAR loader specify the inputs. checks/a1.py draws the blank audit table.

## data

How can the same annotations support pair training and retrieval? Track image identity through shuffles and split changes.

The COCO API and torchvision Flickr30k loader describe the formats. SCAN section 4.1 gives the splits. checks/data.py checks the fixture and draws the blank grid.

## repository

Which loss does the launch script train? Trace flags and defaults to one update before and after pruning.

TinyCLIP code at ad981bf, paper sections 3.1 and 4.1, supplement Table 8. checks/repository.py verifies the loss weights, gather gradients and the identical-input floor.

## experiment

Which comparison fits in 6 GB? Fix the candidate pool, count known bytes, measure the rest.

Micikevicius et al. section 3.1, TinyCLIP Table 2. checks/experiment.py verifies the bytes and the accumulation gradient.

## results

Was a gain worth its cost? Fill one row per run and pair by seed.

TinyCLIP Table 1 and Figure 6, CLIP-KD Table 3. checks/results.py verifies the synthetic differences.

## redundancy

Where do a block's weights and MACs sit? Count both and find the length where attention takes over.

Vaswani et al. sections 3.2.2 and 3.3, TinyCLIP Table 1. checks/redundancy.py verifies the ledger against ViT-B/32.

## soft-labels

What does the winner hide? Compare two teachers that pick the same class and rank the others differently.

Hinton et al. section 2 gives temperature and combined targets. checks/soft-labels.py verifies the probabilities, the log ratios and the limits.

## t-squared

Why does the soft gradient shrink? Expand both softmaxes at high temperature and tabulate the norms.

Hinton et al. sections 2 and 2.1 give the logit-matching limit. checks/t-squared.py verifies the gradient, the table and the error orders.

## families

Which differences may the student keep? Rotate one representation and apply three losses.

Gou et al. figure 3 gives the three families. checks/families.py verifies the invariances and residuals.

## fitnets

How does a narrow layer learn from a wide one? Trace one adapter gradient and the two training passes.

Romero et al. sections 2.2 and 2.3 and table 4 give the method and the MNIST evidence. checks/fitnets.py verifies the gradients and parameter counts.

## transfer

Can two networks agree on where they respond? Pool two channels, swap them, then find what the map ignores.

Zagoruyko and Komodakis section 3.1 and table 1 give the maps and the CIFAR-10 evidence. checks/transfer.py verifies the invariances.

## relational

Can we agree without sharing coordinates? Compare mean-normalised distances and triple angles, and see that a shear is penalised while a rotated, scaled copy is not.

Park et al. Eqs. 5 to 10. See checks/relational.py.

## crd

How can the student identify its teacher counterpart? Derive the best binary critic and trace a negative bank.

Tian et al. Eqs. 4 to 7, 18, 19 and Table 1. See checks/crd.py.

## decoupled

Why separate the true class from the others? Split forward KL at the label, then free the two weights.

Zhao et al. Eqs. 1 to 7. See checks/decoupled.py.

## deit

Can a transformer learn two readouts? Follow one label and teacher disagreement through both heads.

Touvron et al. section 4 and Table 3. See checks/deit.py.

## patient

What happens if the teacher sees a different crop? An independent teacher view turns the target into its mean over views.

Beyer et al. section 3 and Table 1. See checks/patient.py.

## dino

Who teaches when labels are missing? Trace a multi-crop step and tell two collapses apart.

Caron et al. Eqs. 1 to 5. See checks/dino.py.

## sequence-kd

Can a teacher supply a simpler translation target? Follow a tree where greedy decoding misses the best string, then count what one target discards.

Kim and Rush sections 3.1 and 3.2 and Table 1. checks/sequence-kd.py verifies the tree and the prefix decomposition.

## reverse-kl

Whose mistakes get the most weight? Score a spread and a narrow student under both directions.

Agarwal et al. pages 3 to 6. checks/reverse-kl.py verifies each term.

## on-policy

Who chooses the prefixes during training? Trace one student rollout that leaves the reference, and the update it causes.

Agarwal et al. section 3.1 and Algorithm 1. checks/on-policy.py verifies the losses, gradients and the omitted derivative.

## traces

What can an intermediate solution teach? Compare answer-only, auxiliary and concatenated targets, then audit the steps.

Hsieh et al. section 3.2, equation 5 and Tables 1 and 2. checks/traces.py verifies the counts and differences.

## magnitude

Can the smallest weights go first? Bound what one deletion costs, show that rescaling changes the ranking without changing the function, and measure loss before and after retraining.

Han et al. section 3 and Table 1. checks/magnitude.py verifies the rescaling, the refit and the curvature example.

## structured

Why can sparse weights leave runtime unchanged? Cut one channel and one head from every matrix that touches it and check that the compact output matches the masked one.

Michel et al. sections 2.3 and 4. TinyCLIP section 3.2 and prune methods. checks/structured.py verifies both equalities and the counts.

## learned-masks

Can training choose which units survive? Derive the hard concrete gate, price the expected size, and compare the paper's penalty with the code's.

Louizos et al. equations 10 to 16. TinyCLIP equations 6 to 8 and code. checks/learned-masks.py verifies the gate probabilities, the expected count and the penalty slopes.

## lottery

Do the surviving weights' starting values matter? Reset one mask to the original and to a fresh draw.

Frankle and Carbin sections 1 and 2. checks/lottery.py verifies the survivor count.

## affinity

What can a student copy when the classes change every batch? Work three pairs, differentiate one cell and show what matching both directions fixes.

Wu et al. sections 3.1 and 4.1, Table 2, and the repo's soft loss. checks/affinity.py verifies the softmaxes, the gradient, the loss floor and the shared shift.

## inheritance

Why start a smaller tower from nothing? Trace the manual layer and channel rule, then the learned gates, and show that slicing changes outputs.

Wu et al. section 3.2, Tables 3 and 4, weight_inherit.py and model.py. checks/inheritance.py verifies the indices, the QKV slicing, the width ratio and the LayerNorm example.

## stages

Why cut in steps? Separate the teacher from the checkpoint and compare at equal epochs and at equal compute.

Wu et al. section 3.3, Algorithm 1, section 4.1, Table 6 and the auto scripts. checks/stages.py verifies the fractions, the assumed cost model and the step count.

## clip-kd

Which loss helped? Read CLIP-KD's table and cross initialisation with loss.

Yang et al. Eqs. 4-18 and Tables 1, 5, 6 and 7. checks/clip-kd.py verifies the gains and the loss identities.

## mobileclip

Can teacher inference move offline? Store embeddings per view, rebuild the batch and compute when caching pays.

Vasu et al. section 3, Tables 3 and 4, and Appendix D. checks/mobileclip.py verifies the times, the bytes and the two batches.

## formats

Which changes can a number keep? Round one small step above and below 1, then add it four times.

Mixed precision sections 3.1 to 3.3 and Jacob et al. equation 1. checks/formats.py verifies gaps, limits and tie rounding.

## ptq

How do we choose a range after training? Sweep a threshold over 100 bulk values and one outlier, then check a held-out layer.

Nagel et al. sections 2.2 and 3.1 and Jacob et al. equations 3 to 6. checks/ptq.py computes the sweep and layer errors.

## qat

Can a weight learn through rounding? Trace a latent weight across a boundary and compare the export with the simulation.

Jacob et al. section 3 and Nagel et al. section 4.1. checks/qat.py verifies the surrogate, the trajectory and the integer product.

## lora

How can a dense layer adapt with far less trainable state? Derive both factor gradients, count state and merge.

Hu et al. sections 4.1 and 4.2. checks/lora.py verifies gradients, merge and counts.
