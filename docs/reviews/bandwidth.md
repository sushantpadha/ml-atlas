DRAFTED (needs Astra verification): Tier full.

Sources opened with a web fetch tool on 2026-12-29, which returns summaries and short quotes: NVIDIA A100 whitepaper (2020), T4 datasheet (December 2018), H100 product page, RTX laptop comparison page, Jia et al. section 3.7, CUDA Best Practices Guide 12.9 sections 8.2.1 and 9.1, FlashAttention Figure 1.

Checks run: python3 checks/bandwidth.py passed, npm run check passed. The CPU path of the timing sample ran.

Checks not run: npm run browser. It needs Chrome, which this machine lacks.

Untested GPU code: copy_rate with device "cuda". It is labelled in the chapter.

Double-check:

- NVIDIA pages for the T4 disagree. This datasheet says 300 GB/s and other NVIDIA pages say 320 GB/s. The chapter uses 300.
- The 19 TB/s for on-chip SRAM is from FlashAttention Figure 1 for the whole A100.
- The RTX 4050 Laptop data rate of 16 Gbit/s per wire is an assumption, stated as one. Sushant can read the memory clock on the laptop.
- Jia et al. print both bandwidths in GiB/s, while the CUDA guide gives the V100 peak as 898 GB/s. The ratio is quoted within one source.
