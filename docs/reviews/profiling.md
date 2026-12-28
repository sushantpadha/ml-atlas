DRAFTED (needs Astra verification): Tier standard.

Sources opened on 2026-12-29 with a web fetch tool, which returns summaries and short quotes: Horace He's article, the Nsight Compute Profiling Guide (roofline, warp states, occupancy, replay and serialisation), Williams et al. for ceilings.

Checks run: python3 checks/profiling.py passed, npm run check passed. The CPU path of the profiler sample ran.

Checks not run: npm run browser. It needs Chrome, which this machine lacks. The table has three text columns. Check it at 390 px.

Untested GPU code: the CUDA branch of the profiler sample. The chapter says so.

Double-check:

- The opening example with 100, 60 and 8 ms is invented.
- The table of symptoms is our summary. Please test two or three rows on the laptop.
- The sorting key for GPU time has changed names between PyTorch versions.
