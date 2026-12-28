DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao, FlashAttention-2 (abstract, sections 3.1 to 3.3, section 4, Table 1), NVIDIA A100 whitepaper.

Checks run: python3 checks/flashattention-2.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested: no GPU kernel ran.

Double-check:

- The 76 percent limit is our estimate. It counts the exponential as one operation and assumes no overlap at all. The paper does not give it. It happens to sit just above the reported 73 percent.
- The example with 64 blocks uses invented batch and head counts.
- Our cut in the figure shows four warps, as in the paper's description of splitting Q across 4 warps.
