PASS: every remaining claim is supported by a source or the check script, apart from the minor items under Unverified.

Checked (2026-12-30): OpenAI's Triton introduction, tutorials 02 and 03, Tillet et al. 2019 (abstract, sections 1 and 5.2), FlashAttention-3 section 4, the FlashAttention-4 post. The traffic counts, the online softmax recurrence and both kernels (Triton 3.9.0 interpreter).

Fixed: 90 to 54 input blocks is for the first nine output blocks, not the whole 9 by 9 grid. The softmax factor of 4.2 is against the chain of five operations, and the same table has torch.softmax at 1314 GB/s. Removed the claim that FlashAttention-3 left Triton because it hides warps. Removed an uninspected claim about the code the compiler generates for the attention kernel. The 2.7 times figure is the forward pass in BF16.

Added claims: history from the 2019 paper and OpenAI's 2021 release, online softmax recurrence, attention traffic of 17.3 million words, RMS normalisation question.

Unverified: neither kernel has been compiled or timed on a GPU (no working CUDA device here). "A program on tiles has no name for a group of warps" is our reading of the language as OpenAI describes it. The tutorial names no card for the softmax table.

Where to look: book/chapters/triton.mdx, sections attend and limits. The new source key is triton-paper.

Strict review (issue #9, 2026-12-30): the attention section was a two-sentence stub and now explains the kernel and its traffic. The abstract claimed a limit on schedules that the body never supported, so the limits section now gives it with a source.
