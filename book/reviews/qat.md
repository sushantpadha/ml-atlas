PASS. Checked Jacob et al. section 3, equations 12 to 14 and Table 4.1, and Nagel et al. section 4.1, equations 36 and 37, and Tables 6 and 10. Equation 14 matches the PDF with gamma as the batch norm scale. The opening now says why slope 1 is a reasonable substitute. Added a matched comparison with post-training quantisation, which the chapter lacked. The integer check accumulates in 64 bits and asserts that the sums fit in 32. It is simulated in PyTorch, and no deployment kernel ran.

Sources opened: Jacob et al. (arXiv 1712.05877) pp. 5-6, section 3, equations 12 to 14 and Table 4.1. Nagel et al. (arXiv 2106.08295) pp. 19-20, section 4.1, equations 36 and 37, and pp. 17 and 24, Tables 6 and 10. Read from the PDF text.

Figure: `staircase.svg` is our own, computed by `checks/qat.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/qat.py` tests the surrogate gradient, the average slope of the staircase, the latent trajectory and an integer versus fake-quantised matrix product (0 of 8192 mismatches on CPU).

Source figures:

- `ste.webp`: Nagel et al., Figure 10, https://arxiv.org/abs/2106.08295. CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/).
- `simulated.webp`: Jacob et al., Figure 1.1(a,b), https://arxiv.org/abs/1712.05877. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added the origin of the straight-through estimator (Bengio et al., 2013, section 4). Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `ste.webp` -> `ste.svg` (Original schematic adapted from Nagel et al. (2021), Figure 10.); `simulated.webp` -> `simulated.svg` (Original schematic adapted from Jacob et al. (2017), Figure 1.1.) No third-party artwork remains for these figures.
