PASS. Reviewed the V100 occupancy chapter and ran `checks/occupancy.py` in the AIML environment.

- Checked the PCIe load latency and clock in Jia et al. (Table 3.1 and Figure 3.2), the SM count in the Volta whitepaper (PDF p. 13), and the occupancy and FMA limits in the Volta tuning guide (§1.4.1). Checked register allocation and independent instruction issue against CUDA Best Practices (§10).
- Fixed the bandwidth input, replaced the impossible 256-register case, and derived a whole-block residency bound. The check recomputes the table and tests the fixed-latency bandwidth model with a toy queue.
- Added the assumptions behind the model and removed unsupported performance thresholds. The model has no hardware throughput measurements.

Strict review (issue #9, 2026-12-30): no change to the argument.
