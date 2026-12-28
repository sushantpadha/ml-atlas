DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao et al. FlashAttention (section 3.1, Theorem 2, Proposition 3 and the block sizes in Algorithm 1), NVIDIA A100 whitepaper for the L2 cache.

Checks run: python3 checks/attention-tiling.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- The paper chooses rectangular blocks. Its row block is at most d. We use square tiles for a simpler count and get the same order.
- Proposition 3 says that no exact algorithm reaches a lower order for all M between d and N times d. The chapter paraphrases this.
- Our loop has queries outside and keys inside. Algorithm 1 of the first paper has it the other way round. FlashAttention-2 uses our order.
- The L2 argument assumes that keys and values of the head stay cached while all SMs read them.
