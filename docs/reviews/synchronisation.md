DRAFTED (needs Astra verification): Tier standard, satellite of gpu-tiled-matmul. No pack; written from the SPINE entry, the graph entry, neighbouring chapters and official documentation. The light style review was not run.

Sources opened with a web fetch tool on 2026-12-30, which returns summaries and short quotes: CUDA Programming Guide (C++ language extensions, advanced kernel programming), CUDA Best Practices Guide 12.9 (__syncwarp).

Checks run: python3 checks/synchronisation.py passed. It enumerates the interleavings of two threads over one and two tile steps. npm run check was not run.

Untested GPU code: the CUDA fragment has not been compiled.

Double-check:

- The enumeration assumes writes are visible at once, which is stronger than real hardware. The chapter says so.
- The documentation says __syncthreads waits for all non-exited threads. The early-return paragraph rests on that.
- That __syncthreads orders memory accesses is quoted only in part; check the wording on the language extensions page.
