DRAFTED (needs Astra verification): Tier standard.

Sources opened with a web fetch tool on 2026-12-29, which returns summaries and short quotes: CUDA Best Practices Guide 12.9.1 PDF (Occupancy, Calculating Occupancy), Jia et al. (Table 3.1, Figure 3.2, Table 4.1). The Scaling Book GPU chapter was read in full from its repository.

Checks run: python3 checks/occupancy.py passed, npm run check passed. The script also simulates Little's law with a toy queue.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Hardware specs, V100 from 2017: 80 SMs, 65536 registers per SM, 898 GB/s, 1380 MHz, 96 KB of shared memory at most.

Double-check:

- The last column of the table is our estimate and is labelled so. It assumes one load of 128 bytes per warp in flight, unloaded latency and perfect coalescing. Latency grows under load, so a real kernel needs more warps.
- The statement that switching warps saves no registers and is therefore free is general CUDA knowledge. The guide pages we could open did not contain the section on register dependencies.
- The remark about matrix kernels at low occupancy is a possibility, not a measurement.
