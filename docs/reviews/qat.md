DRAFTED (needs review): Tier full (heavy form).

Sources opened: Jacob et al. (arXiv 1712.05877) pp. 5-6, section 3, equations 12 to 14 and Table 4.1. Nagel et al. (arXiv 2106.08295) pp. 19-20, section 4.1, equations 36 and 37. Read from the PDF text.

Figure: `staircase.svg` is our own, computed by `checks/qat.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/qat.py` tests the surrogate gradient, the latent trajectory and an integer versus fake-quantised matrix product (0 of 8192 mismatches on CPU).

Double-check:

- The integer path is simulated in PyTorch, not run on a deployment kernel.
- Equation 14 is transcribed from the PDF with gamma as the batch norm scale.
