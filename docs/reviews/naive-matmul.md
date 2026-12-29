DRAFTED (needs Astra verification): Tier standard, satellite of gpu-tiled-matmul.

No pack. Written from the gpu-tiled-matmul frame, SPINE and the coalescing, memory and roofline chapters. Sources opened on 2026-12-30 by web fetch: CUDA programming guide (warps of consecutive thread IDs), 12.9 programming guide section 3.2 (thread ID x + y Dx), 12.9 best practices guide (32-byte transactions, first part of the page only).

Checks run: python3 checks/naive-matmul.py passed; the page sample matches the script. npm run check and npm run browser not run.

The CUDA kernel is uncompiled and untested.

Double-check:

- 5n^3 and 33n^3 bytes are warp requests before any cache, one load instruction at a time, with aligned arrays and n a multiple of 32. The page does not claim device traffic.
- 550 GB is requested bytes. 221 ms is a model with coalescing and no cache reuse.
- A100 peaks and the 32 registers per thread are taken from the roofline and memory chapters.
