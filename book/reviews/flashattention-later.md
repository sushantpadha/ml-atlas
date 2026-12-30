PASS. Every remaining claim is supported by Zadouri et al. (March 2026, arXiv:2603.05451v1) or checks/flashattention-later.py; the items below are minor and unverified.

Checked: tile estimates, Table 1 (including shared memory), Sections 2.2, 3, 3.1.3, 3.1.4 and 5.1 through a web fetch tool, which returns summaries and short quotes. No local extraction of the paper exists. The check script passes. The coordinator runs the npm checks.

Fixed (Check commit): the peak-rate comparison, attribution of the H100 estimate, scope of the benchmark to the dated paper and software, removal of a check for an unrelated cubic.

Added claims: shared-memory row (Table 1); bounds ratio d/128 (check script); 10 to 25% emulated exponentials and degree-3 accuracy (Section 3.1.3); rescaling threshold (3.1.4); tensor memory, two-block backward pass (Sections 2.2 and 3); B300 exponential rate (2.2).

Unverified: no B200 timing was reproduced. Section 5 says B200 while Appendix A.1 says B100 and gives a conflicting software date. The paper states about 71% utilisation; its rounded 1613 TFLOPS over 2250 gives about 72%.

Where to look: book/chapters/flashattention-later.mdx, section tilt.

Strict review (issue #9, 2026-12-30): head width is now d_h, as in the notation page.
