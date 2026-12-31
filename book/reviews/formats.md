PASS. Rederived the spacing, limits, subnormals and both ties, and compared them with PyTorch float16 on CPU, whose rounding matches IEEE 754 ties-to-even. The standard itself was not opened. Checked Micikevicius et al. sections 3.1 to 3.3 and Jacob et al. equation 1. The opening now says what we want from fewer bits and gives the spacing idea before the formula. The gap R/255 is limited to grids that use all 256 codes. Gradual underflow is assumed and stated.

Sources opened: Mixed Precision Training (arXiv 1710.03740) pp. 2-3, sections 3.1 to 3.3. Jacob et al. (arXiv 1712.05877) p. 3, equation 1. Read from the PDF text.

Figure: `grid-at-one.svg` is our own, computed by `checks/formats.py`.

Final edit: unslop and technical-writing passes done.

Checks: `checks/formats.py` tests the gaps, limits, tie rounding and FP32 accumulation in PyTorch.

Source figures:

- `mixed.webp`: Micikevicius et al., Figure 1, https://arxiv.org/abs/1710.03740. arXiv non-exclusive distribution licence (http://arxiv.org/licenses/nonexclusive-distrib/1.0/).

Strict review (issue #9, 2026-12-30): added an abstract, a core statement and a check section, and replaced loose titles with technical ones. Added a BFloat16 question, tested in the check script. Status moved from done to reviewed, because the sign-off covered the old text.

Figure permissions update (issue #5, Part 5): replaced `mixed.webp` -> `mixed.svg` (Original schematic adapted from Micikevicius et al. (2017), Figure 1.) No third-party artwork remains for these figures.
