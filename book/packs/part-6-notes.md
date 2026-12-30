# Part 6 notes

Results, computed numbers and source pages that left a chapter-plan and are in no pack or chapter. These notes are not finished research.

## gpu-tiled-matmul

**Lower bound on reads.** Smith et al., `smith-lb`, Theorem 3.7: on a machine with M words of fast memory, any ordering of the n^3 multiply-adds C <- C + AB of the ordinary algorithm reads at least 2n^3/sqrt(M) - 2M words. The C = AB form (Corollary 3.8, a further n^2 lower) is stated in `cache-tiled-matmul`, section `which`, without proof. The bound excludes Strassen and recomputation, so "optimal" always needs "for the ordinary algorithm".

Proof in outline (Lemmas 3.4-3.6 and Theorem 3.7). Cut the run into segments of R reads. A segment can use at most M + R distinct entries of A, B and C. By the discrete Loomis-Whitney inequality, N_A, N_B and N_C entries allow at most sqrt(N_A N_B N_C) multiply-adds, at most ((M + R)/3)^(3/2) in a segment. Count the segments needed for n^3 multiply-adds, then take R = 2M.

**Attaining it to leading order:** hold a b by b tile of C with b about sqrt(M), and stream one column of A and one row of B at a time.

**Several SMs (our derivation, check it).** With p SMs, sum the bound over them, with M per SM. Loads may be served by L2, so it bounds traffic into the SMs and not device memory.

**A100 tile size against L2.** L2 returns 5120 bytes per clock (`ampere` p. 35), 7219 GB/s at 1410 MHz. Against 312 TFLOPS the balance point is 43 operations per byte, so float16 tiles (I about b/2) need b of about 87.

**Pages and credit.** `smith-lb` pp. 3-8 (proof and schedules). `hongkung` pp. 2-3 and 6 (pebble game and the n^3/sqrt(M) order, Hong and Kung 1981). `ballard11` pp. 1-5 (generalisation). `kung85` pp. 1-4 (balance). Irony et al. 2004, the first use of Loomis-Whitney here, was not opened; the credit comes from `smith-lb` p. 5. Hennessy and Patterson, `caqa6`, pp. 139-141 (blocking, with 2N^3/B + N^2) and pp. 592-594 (systolic arrays, a relative of the tensor core).
