PASS. Reviewed the segment model, cache example and shared-memory qualification. Ran `checks/coalescing.py` in the AIML environment.

- Checked 32-byte segments, permutations, the V100 offset measurements and shared memory broadcasts in CUDA Best Practices 12.9 (§9.2.1 and §9.2.3). Checked A100 40 GB peak HBM bandwidth in NVIDIA's Ampere whitepaper (Table 4).
- Fixed the distinction between segment requests and HBM bytes, qualified the 194 GB/s ceiling, and made the segment fraction count distinct requested words. The figure now gives the exact 12.5% fraction.
- Added the stride derivation. The script checks the four figure patterns, equal addresses, permutations and float16. The A100 example is an estimate.

Strict review (issue #9, 2026-12-30): added the missing abstract.
