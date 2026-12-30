PASS, with minor unverified items listed below.

Checked (2026-12-30): He's article (overhead test, async launches), Nsight Compute Profiling Guide (occupancy, stall advice, replay, clock, cache, serialisation), nvidia-smi definition of utilisation, PyTorch tuning guide (num_workers, synchronisation). checks/profiling.py passed; the CPU profiler path ran.

Fixed: "90% does not depend on the batch, no kernel will fix that" ignored fixed GPU work and CPU/GPU overlap; Amdahl now states that parts run in sequence; GPU sort key is self_device_time_total.

Added: overlapped model t = max(h, g n) and its misfit (check script); y = 2x bound on A100 (check script); replay details and sources above.

Unverified: the symptom table is our summary, untested on hardware. CUDA branch of the sample not run (CUDA did not initialise here). The 100/60/8 ms and 6 ms figures are illustrative. Amdahl attribution is by name only. npm checks and layout not run.

Where to look: the busy section.

Strict review (issue #9, 2026-12-30): named the second operation in the copy and compute schedule, which appeared without introduction.
