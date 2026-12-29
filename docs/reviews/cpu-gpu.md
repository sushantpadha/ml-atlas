DRAFTED (needs Astra verification): Tier full, written at satellite length from the roofline pack. No light style review was run.

Sources opened on 2026-12-30, from saved copies: Lee et al. 2010, CUDA C++ Programming Guide 12.9, CUDA Best Practices Guide 12.9, Hennessy and Patterson 6th edition (text extraction).

Checks run: python3 checks/cpu-gpu.py passed. npm run check and npm run browser were not run.

Double-check:

- The inequality that the ratio of two rooflines lies between the peak ratio and the bandwidth ratio is our derivation; no published version was looked for.
- Lee et al. give 4.7 for the bandwidth ratio in their text and 141 and 32 GB/s in Table 2. The chapter uses 4.4.
- The explanation of SAXPY exceeding 4.4 (different fractions of peak bandwidth) is read off Tables 2 and 3.
- The offload estimate combines Lee's measured rates with a PCIe 3.0 peak from another setup, and says so.
- Both figures lack an open licence. The owner decides.
