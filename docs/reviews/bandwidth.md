PASS. Every claim is cited, derived in the text or computed by checks/bandwidth.py, apart from the minor items below.

Checked: A100 interface, clocks, L2 bytes per clock and FP32/FP16 peaks (whitepaper), H100 3.35 TB/s, T4 300 GB/s (datasheet text), PCIe gen 3 16 GB/s (Best Practices Guide 9.1), 19 TB/s and 20 MB (Dao et al. Figure 1), V100 750/900 (Jia et al. Table 3.1), RTX 4050 96 bit, PyTorch asynchrony.

Fixed: table and specs had no inline citations. "83% was as good as it got" is now limited to Jia et al.'s microbenchmark. A100 supports PCIe gen 4, now said.

Added claims: A100 PCIe gen 4 doubles the rate (whitepaper).

Unverified, minor: copy_rate on "cuda" is untested, as labelled. The 16 Gbit/s laptop data rate is a stated assumption (this laptop reports a maximum memory clock of 8001 MHz, consistent with it).

Where to look: T4 300 GB/s (other NVIDIA pages say 320). Tier is full but the body is far below 6,000 words and has no history section.

Strict review (issue #9, 2026-12-30): renamed clever section titles.
