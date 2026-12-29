DRAFTED (needs Astra verification): Tier standard, satellite of gpu-tiled-matmul. No pack; written from the SPINE entry, the graph entry, neighbouring chapters and official documentation. The light style review was not run.

Sources opened with a web fetch tool on 2026-12-30, which returns summaries and short quotes: CUDA Programming Guide (writing kernels, compute capabilities), CUDA Best Practices Guide 12.9 (banks, padding, AA^T bandwidths). The V100 latencies are repeated from the memory chapter and Jia et al. was not reopened.

Checks run: python3 checks/shared-memory.py passed. It runs the moving sum block by block on a CPU, counts requests and checks the bank formula against enumeration. npm run check was not run.

Untested GPU code: the CUDA kernel has not been compiled.

Double-check:

- The bank model (word i in bank i mod 32) and the pass count gcd(s, 32) are our derivation from the guide's description. They count conflicts, not cycles.
- The 48 KB opt-in and 163 KB per block limit come from the compute capabilities table.
- Request counts are not device memory traffic; the chapter says so.
