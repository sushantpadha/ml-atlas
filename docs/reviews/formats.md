DRAFTED (needs review): Tier light.

Sources opened: Mixed Precision Training (arXiv 1710.03740) pp. 2-3, sections 3.1 to 3.2. Jacob et al. (arXiv 1712.05877) p. 3, equation 1. Read from the PDF text.

Figure: `grid-at-one.svg` is our own, computed by `checks/formats.py`. No third-party artwork or licence.

Final edit: unslop and technical-writing passes done.

Checks: `checks/formats.py` tests the gaps, limits, tie rounding and FP32 accumulation in PyTorch.

Double-check:

- FP16 range, subnormals and tie-to-even follow IEEE 754; the standard was not opened, PyTorch behaviour confirms them.
- The underflow example assumes gradual underflow and checks both sides of the rounding threshold on CPU.
