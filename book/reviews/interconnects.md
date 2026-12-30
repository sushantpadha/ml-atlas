PASS, with minor unverified items listed below.

Checked (2026-12-30): Scaling Book GPU chapter (NVLink, network cards, fat tree, NVL72, measured all-reduce), NVIDIA H100 page, CUDA Best Practices Guide (PCIe gen 3), T4 datasheet page, ZeRO section 6.2 on fused buffers. checks/interconnects.py passed.

Fixed: the eight-senders answer omitted the two NVLink stages (about 13 ms without overlap, not 5); 989 TFLOPS is now named; the 370 GB/s figure needs about 10 GB per GPU; "slowest path so far was device memory" removed.

Added: Little's law reading of LW, packing arithmetic, fused buffers (ZeRO), the model predicting 96% at 58 MB where all-reduce measures far less (check script).

Unverified: L = 5 microseconds is assumed. 989 TFLOPS was not reopened in a datasheet (Scaling Book gives 990). Kaggle's two T4s were not measured. "Tensor parallelism usually stays within a server" is a paraphrase of the Scaling Book's takeaway (at most two nodes). npm checks and layout not run.

Where to look: the measured-rate paragraph.

Strict review (issue #9, 2026-12-30): renamed an unclear table column.
