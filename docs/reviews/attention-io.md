DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao et al. FlashAttention (section 1, Figure 2 left, section 3.2), NVIDIA A100 whitepaper.

Checks run: python3 checks/attention-io.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Double-check:

- The ledger counts three separate kernels with float16 storage and no caching. Real libraries differ.
- The Figure 2 numbers cover forward and backward in the paper's GPT-2 medium setting (length 1024, 16 heads of width 64). We did not reproduce them from shapes.
- The time estimate uses the A100 with 40 GB and gives the matrix units their full 312 TFLOPS.
