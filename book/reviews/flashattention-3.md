PASS. Every remaining claim is supported by Shah et al. (2024, arXiv:2407.08608v2), Dao (2023) or checks/flashattention-3.py.

Checked: abstract, Sections 1, 2.2, 3 and 4, Algorithms 1 and 2, Figure 5 (read from the page image), Tables 2 and 3; schedule arithmetic and figure coordinates. The check script passes. The coordinator runs the npm checks.

Fixed: "up to 740 TFLOPS at head width 128" (width 128 reaches about 650, width 256 about 750); a factor-of-two overlap bound with three overlapping units; the integer-rounding account of outliers in a floating FP8 format; "nothing in the algorithm got worse"; removed an unsupported RTX 4050 remark.

Added claims: exponential throughput 3.9 TFLOPS and the half-as-long ratio (Section 3.1); two-stage pipeline (Section 3.2); backward speedup; ThunderKittens and cuDNN 9 precedent (Section 1); Hadamard rotation (Section 3.3); Table 3 ablations and FP16 error; a check that emulated e4m3 rounding lowers output error with rotation on three seeds.

Unverified: no GPU kernel or FP8 hardware ran. The two-team timing model is ours. The e4m3 emulation is simplified (one scale per tensor, softmax in FP64).

Where to look: book/chapters/flashattention-3.mdx, sections copy and fp8.

Strict review (issue #9, 2026-12-30): head width is now d_h, as in the notation page.
