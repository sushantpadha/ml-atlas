DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, which returns summaries and short quotes: CUDA Best Practices Guide 12.9, Coalesced Access to Global Memory with its three subsections, and the A100 whitepaper for bandwidth.

Checks run: python3 checks/coalescing.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. The figure draws every filled cell from fixed coordinates.

Double-check:

- The packet size of 32 bytes applies to compute capability 6.0 and later.
- The 194 GB/s figure is the A100 peak times one eighth. It is a bound, not a measurement.
- The remark on bank conflicts in shared memory follows the guide's section on matrix products with padding.
