# Part 6 notes

Results, computed numbers and source pages that left a chapter-plan and are in no pack or chapter. These notes are not finished research.

## gpu-tiled-matmul

**Lower bound on reads.** Smith et al., `smith-lb`, Theorem 3.7: on a machine with M words of fast memory, any ordering of the n^3 multiply-adds C <- C + AB of the ordinary algorithm reads at least 2n^3/sqrt(M) - 2M words. The C = AB form (Corollary 3.8, a further n^2 lower) is stated in `cache-tiled-matmul`, section `which`, without proof. The bound excludes Strassen and recomputation, so "optimal" always needs "for the ordinary algorithm".

Proof in outline (Lemmas 3.4-3.6 and Theorem 3.7). Cut the run into segments of R reads. A segment can use at most M + R distinct entries of A, B and C. By the discrete Loomis-Whitney inequality, N_A, N_B and N_C entries allow at most sqrt(N_A N_B N_C) multiply-adds, at most ((M + R)/3)^(3/2) in a segment. Count the segments needed for n^3 multiply-adds, then take R = 2M.

**Attaining it to leading order:** hold a b by b tile of C with b about sqrt(M), and stream one column of A and one row of B at a time.

**Several SMs (our derivation, check it).** With p SMs, sum the bound over them, with M per SM. Loads may be served by L2, so it bounds traffic into the SMs and not device memory.

**A100 tile size against L2.** L2 returns 5120 bytes per clock (`ampere` p. 35), 7219 GB/s at 1410 MHz. Against 312 TFLOPS the balance point is 43 operations per byte, so float16 tiles (I about b/2) need b of about 87.

**Pages and credit.** `smith-lb` pp. 3-8 (proof and schedules). `eecscomplexity` (library `hongkung`) pp. 2-3 and 6 (pebble game and the n^3/sqrt(M) order, Hong and Kung 1981). `ballard2009minimizing` (library `ballard11`) pp. 1-5 (generalisation). `eecs1985` (library `kung85`) pp. 1-4 (balance). Irony et al. 2004, the first use of Loomis-Whitney here, was not opened; the credit comes from `smith-lb` p. 5. Hennessy and Patterson, `caqa6`, pp. 139-141 (blocking, with 2N^3/B + N^2) and pp. 592-594 (systolic arrays, a relative of the tensor core).

## flashattention

**Optimality.** Saha and Ye, `saha2024complexity` (library `attention-io-lb`, arXiv 2402.07443), pp. 3 and 8-10: for M >= d^2 words of fast memory, no algorithm for softmax(QK^T)V has I/O of lower order than N^2 d^2 / M, so FlashAttention is optimal to a constant. Credit optimality to them. Dao's Proposition 3 excludes improvement only over the whole range d <= M <= N d at once. Their abstract says the bound holds even with fast matrix multiplication, and that for M < d^2 a better algorithm than FlashAttention exists and is optimal.

Sketch for ordinary matrix products, from the old plan; check it against the paper: a segment with O(M) words sees O(M/d) whole rows, so it completes O(M^2/d^2) scores, and partial scores add only O(M).

Attention beats the matrix-product bound N^2 d / sqrt(M) by a factor sqrt(M)/d, because the scores are never output.

**Correction to `flash`, Theorem 2.** It gives standard attention Theta(Nd + N^2) accesses for all M >= d. For M < d^2 this conflicts with the matrix-product bound. State M >= d^2.

## zero

The old plan treated this chapter as a survey of distributed training. Its
open points and numbers that the text does not have:

- Operations per byte sent, derived by the plan's writer, not checked against
  `scaling-gpus`. Assumptions: float16, an MLP width of 4d, d the model width,
  L layers, N GPUs, T tokens per GPU, all traffic overlapped with all
  arithmetic. Data parallel 1.5T. Tensor parallel 4.5d/N (two MLP matrices
  and attention). Pipeline 18dL/N. With the H100 balance on NVLink of about
  2200, width 4096 supports about 8 GPUs of tensor parallelism.
- The `data-parallel` text needs about 2200 tokens per GPU, since it lets the
  all-reduce overlap only the backward pass. Overlap with forward and backward
  arithmetic would give about 1466 (two thirds of C/W). Synchronous training
  has no gradient during its forward pass, so settle this before using 1466.
- The all-reduce bound covers an all-reduce, not training. The plan's writer
  found no proof that 3P values is the least that stage 3 must send.
- `caqa6` pp. 987-988 treat bisection bandwidth and p. 649 has an all-reduce
  exercise. The plan's writer found no book on hand that covers ZeRO.
