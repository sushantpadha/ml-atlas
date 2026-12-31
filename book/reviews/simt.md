PASS. Checked NVIDIA CUDA 12.9 SIMT and control-flow descriptions, Lindholm et al. (2008), Figure 4, Hennessy and Patterson, PDF p. 358, and Fung et al. (2007), simulation results.

Rederived the lane efficiency and branch probabilities. Restricted the nested result to leaf instructions and the branch formula to the stated issue model. Clarified partial warps, predication and Volta scheduling.

Python check passed. The CUDA fragment remains uncompiled and the figure reuse licence is unconfirmed.

Strict review for issue #9: Defined divergence and predication before their first use.

- 2026-12-31 (#5): Replaced `lindholm-warp-scheduling.webp` with original SVG diagram (`lindholm-warp-scheduling.svg`). Updated caption to note redrawn provenance.
