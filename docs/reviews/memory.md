DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, which returns summaries and short quotes: NVIDIA A100 whitepaper (2020, Table 4 and the L1 and L2 text), Jia et al. Volta microbenchmarks (Table 3.1, Figure 3.2, Table 4.1), CUDA Best Practices Guide 12.9 (memory sections). The Scaling Book GPU chapter was read in full from its repository, dated 2026-12-13.

Checks run: python3 checks/memory.py passed, npm run check passed.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Hardware specs, A100 SXM4 40 GB as printed in 2020: 108 SMs, 256 KB registers and 192 KB L1 per SM, 40 MB L2, up to 164 KB shared memory per SM. Latencies are for the V100, measured in 2018.

Double-check:

- The text compares a 375 cycle read with 4 cycle dependent multiplies. Both are V100 measurements from the same report.
- The claim that local memory lives in device memory and takes register spills comes from general CUDA knowledge. Confirm it in the CUDA guide.
- No GPU code in this chapter. The pseudocode is not run.
