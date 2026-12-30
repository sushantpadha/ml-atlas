PASS: every remaining claim is supported by a source or the check script, apart from the minor items under Unverified.

Checked (2026-12-30): A100 whitepaper pages 15, 19 to 25 and Table 4, NVIDIA H100 page, Scaling Book GPU chapter, FlashAttention-2 section 3.1, Triton paper section 5.2.1, the docstring of torch.set_float32_matmul_precision.

Fixed: removed the per-core series 256, 512, 1024, since the whitepaper gives 128 FLOPs per clock for a V100 tensor core, not 256. Removed "ordinary cores have not kept pace" as stated: the tensor to float32 ratio is 8, 16, 15 and 29 on V100, A100, H100 and B200. Float32 matmul runs in float32 by default, not "may".

Added claims: V100 as the first tensor cores, operand reuse for M, K, N, the overlap bound, A100 formats, the batch-32 question.

Unverified: the 128 operand count is our model. The whitepaper writes GEMM sizes as m-by-n-by-k, which would make 8x4x8 mean an inner dimension of 8. The chapter keeps inner dimension 4, which matches the 8 by 4 first operand drawn in Figure 8 and the revision question. Worth a second look.

Where to look: book/chapters/tensor-cores.mdx, section operands.

Strict review (issue #9, 2026-12-30): no change to the argument.
