PASS. The CPU check reproduces the scheduling bounds, example utilizations and lane masks.

Checked NVIDIA CUDA 12.9 on SIMT, scheduling, throughput and warp barriers, Jia et al. PDF p. 22, Fung et al. PDF p. 4, and NVIDIA Volta whitepaper PDF pp. 31–33.

Fixed the conditions on the 375-cycle measurement, the constructive scheduling policy, the FP32 throughput example and the scope of the mask trace. Added figure source links. The example scheduler is a model. NVIDIA does not document its physical ready-warp selection policy here.

Strict review for issue #9: read against STYLE.md, no changes needed.

- 2026-12-31 (#5): Replaced `volta-serialised-branches.webp` and `volta-independent-scheduling.webp` with original SVG diagrams (`volta-serialised-branches.svg`, `volta-independent-scheduling.svg`). Updated captions to note redrawn provenance.
