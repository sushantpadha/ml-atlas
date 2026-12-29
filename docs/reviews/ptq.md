DRAFTED (needs review): Tier full (heavy form).

Sources opened: Nagel et al., A White Paper on Neural Network Quantization (arXiv 2106.08295) p. 4 (section 2.2, equations 4 to 7) and pp. 9-10 (section 3.1, Tables 1 and 2). Jacob et al. (arXiv 1712.05877) p. 3, equations 1 to 6. Read from the PDF text.

Figure: `clip-sweep.svg` is our own, computed by `checks/ptq.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/ptq.py` verifies the MSE table, the held-out output errors, the per-channel numbers and the in-range bound.

Double-check:

- Held-out layer is synthetic (seed 0); the reversal between the two rows depends on the chosen 5x weight.
- Table 1 is weight-only and Table 2 activation-only quantisation, averaged over 5 runs.

Source figures:

- `grids.webp`: Nagel et al., Figure 3, https://arxiv.org/abs/2106.08295. CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/), panels rearranged.
