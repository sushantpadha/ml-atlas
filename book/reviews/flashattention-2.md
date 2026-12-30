PASS. Every remaining claim is supported by Dao (2023, arXiv:2307.08691v1) or by checks/flashattention-2.py.

Checked: abstract, Sections 1, 3.1 to 3.3 and 4, Algorithms 1 and 2, Table 1, Figure 5 forward bars at widths 64 and 128 (no mask); all arithmetic. The check script passes. The coordinator runs the npm checks.

Fixed: the claim that passing three quarters of peak needs overlap (it holds only for the width-64 estimate; width 128 is measured at 73%); query-side splitting is now scoped to the forward pass; the backward split, atomics and warp synchronisation are stated; the 72% figure carries its FLOP convention (causal mask not halved).

Added claims: Tillet's priority for the loop swap and sequence split (Section 3.2); single stored logsumexp; 16x ratio as 312 against 19.5 TFLOPS (Section 3.1); GEMM at 80 to 90% (Section 1).

Unverified: no GPU kernel ran. The 76% and 84% shares are our estimate, with the exponential counted as one operation and no overlap.

Where to look: book/chapters/flashattention-2.mdx, sections slow and blocks.

Strict review (issue #9, 2026-12-30): head width is now d_h, as in the notation page.
