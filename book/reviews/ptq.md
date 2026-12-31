PASS. Checked Nagel et al. section 2.2, section 3.1 and Tables 1 and 2, and Jacob et al. equations 1 to 6. Added the rough optimum for one outlier, which explains why min-max and MSE ranges agree at 8 bits and part at 4, and tested it against the sweep. Removed the claim that 4 bits alone cause the output errors. Table 2 now names its FP32 weights and gives the authors' reason for cross-entropy as a motivation. The held-out layer is synthetic with seed 0, and its reversal depends on the chosen weight of 5.

Sources opened: Nagel et al., A White Paper on Neural Network Quantization (arXiv 2106.08295) p. 4 (section 2.2, equations 4 to 7) and pp. 9-10 (section 3.1, Tables 1 and 2). Jacob et al. (arXiv 1712.05877) p. 3, equations 1 to 6. Read from the PDF text.

Figure: `clip-sweep.svg` is our own, computed by `checks/ptq.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/ptq.py` verifies the MSE table, the rough optimum at 4 and 8 bits, the held-out output errors, the per-channel numbers and the in-range bound.

Source figures:

- `grids.webp`: Nagel et al., Figure 3, https://arxiv.org/abs/2106.08295. CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/), panels rearranged.

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones.  Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `grids.webp` -> `grids.svg` (Original schematic of symmetric signed, symmetric unsigned, and asymmetric 8-bit grids.) No third-party artwork remains for these figures.
