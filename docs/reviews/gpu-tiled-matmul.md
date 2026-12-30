PASS. Reviewed the traffic model, tile reuse and block synchronization. Ran `checks/gpu-tiled-matmul.py` in the AIML environment.

- Checked A100 40 GB peaks in the Ampere whitepaper (Table 4), thread block limits in the CUDA Programming Guide, and V100 effective-bandwidth measurements and bank behavior in CUDA Best Practices (§9.2.3).
- Fixed the assumptions behind ideal HBM timings, accounted for output stores separately, and made the launch shape and multi-output tile condition explicit. Recomputed traffic and compared the CPU tile loop against PyTorch for three widths.
- The CUDA kernel remains uncompiled and unrun. Its synchronization and shared-memory indexing were reviewed statically. The A100 example estimates bounds and the CUDA guide reports the V100 measurements for its own kernels.

Strict review (issue #9, 2026-12-30): answered the question about L2 hits, which the text had left open.
