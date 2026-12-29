DRAFTED (needs review): Tier full (heavy form).

Sources opened: Jacob et al. (arXiv 1712.05877) pp. 5-6, section 3, equations 12 to 14 and Table 4.1. Nagel et al. (arXiv 2106.08295) pp. 19-20, section 4.1, equations 36 and 37. Read from the PDF text.

Figure: `staircase.svg` is our own, computed by `checks/qat.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/qat.py` tests the surrogate gradient, the latent trajectory and an integer versus fake-quantised matrix product (0 of 8192 mismatches on CPU).

Double-check:

- The integer path is simulated in PyTorch, not run on a deployment kernel.
- Equation 14 is transcribed from the PDF with gamma as the batch norm scale.

Source figures:

- `ste.webp`: Nagel et al., Figure 10, https://arxiv.org/abs/2106.08295. CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/).
- `simulated.webp`: Jacob et al., Figure 1.1(a,b), https://arxiv.org/abs/1712.05877. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).
