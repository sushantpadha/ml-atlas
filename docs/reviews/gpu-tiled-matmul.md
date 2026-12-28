DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, which returns summaries and short quotes: CUDA Best Practices Guide 12.9, Shared Memory in Matrix Multiplication (C=AB), and the A100 whitepaper. The Scaling Book GPU chapter was read in full from its repository.

Checks run: python3 checks/gpu-tiled-matmul.py passed, npm run check passed. The script runs the same block loop on a CPU, compares it with torch and counts loads.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested GPU code: the CUDA kernel. It has not been compiled. The chapter and the listing both say so.

Double-check:

- The 354 ms estimate ignores the L2 cache, which would catch some repeated reads. It is a count for no reuse at all.
- The kernel assumes blocks of 32 by 32 threads. Please compile it, compare with torch.matmul and time it on the laptop.
- The guide uses __syncwarp for the version that stages only A. Our kernel stages both, so it needs __syncthreads.
