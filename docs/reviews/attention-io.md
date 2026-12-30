PASS. The ledger, Roofline bounds, and benchmark are supported.

Checked the decimal MB totals, dense product operation counts, width dependence, and fusion savings with `checks/attention-io.py`. Williams et al., Section 3, gives the Roofline bound. NVIDIA's A100 whitepaper, Table 1 and page 16, gives the hardware peaks. Dao et al., Figure 2 left and Section 3.2, give the benchmark and explain backward recomputation.

Fixed the cache assumptions, distinguished peak-based bounds from runtimes, and limited the head-count claim to fixed head width. Added a checked FP32 comparison and the published benchmark configuration. The GPU benchmark was verified against the paper.

Strict review (issue #9, 2026-12-30): no change to the argument.
