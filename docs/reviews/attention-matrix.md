DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Dao et al. FlashAttention (sections 1, 2.1 and 3.1), NVIDIA A100 whitepaper.

Checks run: python3 checks/attention-matrix.py passed, npm run check passed. The figure coordinates are computed in the script.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. Check that the labels of the two capacity lines stay clear of the dashed line for Q, K and V.

Double-check:

- 192 KB is the full L1 and shared memory of an SM. At most 164 KB can be shared memory, so 313 is optimistic.
- The memory table earlier in this part prints 20 MB for the same total in binary units. This chapter says 21 MB in decimal units.
