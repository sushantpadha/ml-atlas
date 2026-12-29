DRAFTED (needs Astra verification): Tier full, written at satellite length from the roofline pack. No light style review was run.

Sources opened on 2026-12-30, from saved copies: CUDA C++ Programming Guide 12.9, Jia et al. (V100 microbenchmarks), Hennessy and Patterson 6th edition (text extraction).

Checks run: python3 checks/throughput.py passed. npm run check and npm run browser were not run.

Double-check:

- Hennessy and Patterson give 400 to 40,000 times for bandwidth. The pack said 32,000; the chapter uses 40,000, which matches the text and Figure 1.9.
- The batch table is invented and labelled so on the page.
- The bound X <= min(n/L0, C) is our arrangement of Little's law; no published version was looked for.
- Jia et al. label device bandwidth GiB/s (900 theoretical, 750 measured). The chapter uses 898 GB/s from clock and bus width, which the NVIDIA Best Practices Guide also gives.
- The Figure 1.9 excerpt has no open licence. The owner decides.
- Hennessy and Patterson has no entry in src/sources.json because no link to it was opened.
